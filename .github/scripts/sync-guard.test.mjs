import test from 'node:test';
import assert from 'node:assert/strict';
import { readFileSync } from 'node:fs';
import { analyzeFiles, commentBody, MARKER, syncGuard, githubApi } from './sync-guard.mjs';

const repo = 'owner/constitution';
const pr = 7;
const changes = (...names) => names.map(filename => ({ filename, status: 'modified' }));
const botComment = body => ({ id: 99, body, user: { login: 'github-actions[bot]' } });

function mockApi({ files = [], labels = [], comments = [], available = [{ name: 'needs-sync' }], changedFiles = files.length } = {}) {
  const mutations = [];
  const api = async (method, path, body) => {
    if (method === 'GET' && path.endsWith(`/pulls/${pr}`)) return { labels, changed_files: changedFiles };
    mutations.push({ method, path, body });
    return {};
  };
  api.paginate = async path => {
    if (path.endsWith('/files')) return files;
    if (path.endsWith('/comments')) return comments;
    if (path.endsWith('/labels')) return available;
    throw new Error(`Unexpected mock path: ${path}`);
  };
  return { api, mutations };
}

test('docs-only and empty changes need no label or comment', async () => {
  for (const files of [[], changes('README.md', 'translation/README.md', 'site/src/pages/index.astro')]) {
    const mock = mockApi({ files });
    assert.deepEqual(await syncGuard({ ...mock, repo, pr }), { units: [] });
    assert.deepEqual(mock.mutations, []);
  }
});

test('EN-only and HU-only changes label and comment without empty-pipeline failures', async () => {
  for (const language of ['articles', 'translation']) {
    const mock = mockApi({ files: changes(`${language}/01-state.md`) });
    assert.deepEqual(await syncGuard({ ...mock, repo, pr }), { units: ['1'] });
    assert.equal(mock.mutations.length, 2);
    assert.ok(mock.mutations.some(call => call.path.endsWith('/labels')));
    assert.ok(mock.mutations.find(call => call.path.endsWith('/comments')).body.body.includes('nem kell lefordítanod'));
  }
});

test('paired units cancel, while a changed preamble is named correctly', () => {
  assert.deepEqual(analyzeFiles(changes('articles/01-state.md', 'translation/01-state.md', 'articles/00-preamble.md')), ['Preambulum']);
});

test('renames include old and new identities, even when leaving the layer', () => {
  assert.deepEqual(analyzeFiles([{ filename: 'archive/renamed.md', previous_filename: 'translation/05-old.md', status: 'renamed' }]), ['5']);
  assert.deepEqual(analyzeFiles([{ filename: 'articles/02-new.md', previous_filename: 'articles/01-old.md', status: 'renamed' }]), ['1', '2']);
  assert.deepEqual(analyzeFiles([
    { filename: 'articles/01-new.md', previous_filename: 'articles/01-old.md', status: 'renamed' },
    { filename: 'translation/01-new.md', previous_filename: 'translation/01-old.md', status: 'renamed' },
  ]), []);
});

test('deleted units and special filenames are treated as data', () => {
  assert.deepEqual(analyzeFiles([{ filename: 'articles/101-$(touch malicious).md', status: 'removed' }]), ['101']);
  assert.deepEqual(analyzeFiles(changes('articles/101-still-safe`value`.md')), ['101']);
});

test('paired update removes stale label and updates the existing bot comment', async () => {
  const mock = mockApi({ files: changes('articles/01-state.md', 'translation/01-state.md'), labels: [{ name: 'needs-sync' }], comments: [botComment(MARKER + '\nOld text')] });
  await syncGuard({ ...mock, repo, pr });
  assert.deepEqual(mock.mutations.map(call => call.method), ['DELETE', 'PATCH']);
  assert.ok(mock.mutations[1].body.body.includes('címkét levettük'));
});

test('existing identical bot comment is not duplicated and a user cannot impersonate it', async () => {
  const files = changes('articles/01-state.md');
  const body = commentBody(['1'], repo);
  const unchanged = mockApi({ files, labels: ['needs-sync'], comments: [botComment(body)] });
  await syncGuard({ ...unchanged, repo, pr });
  assert.deepEqual(unchanged.mutations, []);
  const spoofed = mockApi({ files, labels: ['needs-sync'], comments: [{ id: 11, body, user: { login: 'contributor' } }] });
  await syncGuard({ ...spoofed, repo, pr });
  assert.equal(spoofed.mutations[0].method, 'POST');
});

test('new mismatch updates the single comment and missing repository label is created', async () => {
  const mock = mockApi({ files: changes('translation/02-new.md'), comments: [botComment(commentBody(['1'], repo))], available: [] });
  await syncGuard({ ...mock, repo, pr });
  assert.deepEqual(mock.mutations.map(call => call.method), ['POST', 'POST', 'PATCH']);
  assert.equal(mock.mutations[0].body.name, 'needs-sync');
  assert.ok(mock.mutations[2].body.body.includes('**2**'));
});

test('truncated, oversized, or changing file lists fail before mutations', async () => {
  for (const changedFiles of [2, 3001]) {
    const mock = mockApi({ files: changes('articles/01-state.md'), changedFiles });
    await assert.rejects(syncGuard({ ...mock, repo, pr }), /file.list|file list/);
    assert.deepEqual(mock.mutations, []);
  }
});

test('API adapter paginates more than 100 results with a mocked fetch', async t => {
  const pages = [];
  t.mock.method(globalThis, 'fetch', async url => {
    pages.push(url);
    return { ok: true, status: 200, json: async () => url.endsWith('page=1') ? Array.from({ length: 100 }, (_, id) => ({ id })) : [{ id: 100 }] };
  });
  const api = githubApi('synthetic-test-token');
  assert.equal((await api.paginate('/repos/owner/repo/issues/7/comments')).length, 101);
  assert.equal(pages.length, 2);
});

test('privileged workflow executes only a trusted main-base script with no PR code', () => {
  const workflow = readFileSync(new URL('../workflows/sync-guard.yml', import.meta.url), 'utf8');
  const job = workflow.split('\n  needs-sync:\n')[1];
  assert.ok(job.includes("github.event.pull_request.base.ref == 'main'"));
  assert.ok(job.includes('ref: ${{ github.event.pull_request.base.sha }}'));
  assert.ok(job.includes('persist-credentials: false'));
  assert.ok(job.includes('run: node .github/scripts/sync-guard.mjs'));
  assert.ok(!job.includes('head.sha') && !job.includes('npm ') && !job.includes('gh pr checkout'));
  assert.ok(workflow.includes('run: npm run check'));
});

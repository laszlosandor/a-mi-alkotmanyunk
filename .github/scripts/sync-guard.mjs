// Executed with a write token only from the trusted main base (see workflow).
// PR filenames are data. No PR checkout, imports, shell interpolation, or dependencies.
import { pathToFileURL } from 'node:url';

export const MARKER = '<!-- sync-guard:needs-sync -->';
const LABEL = 'needs-sync';
const BOT = 'github-actions[bot]';

export function analyzeFiles(files) {
  const changed = { articles: new Set(), translation: new Set() };
  for (const file of files) {
    // Renaming away from a layer/article still changes that original unit.
    for (const filename of [file.filename, file.previous_filename]) {
      if (typeof filename !== 'string') continue;
      const match = /^(articles|translation)\/(\d+)-[^/]+\.md$/.exec(filename);
      if (!match) continue;
      const number = Number(match[2]);
      if (number > 101) continue; // Invalid units fail the separate content gate.
      changed[match[1]].add(number);
    }
  }
  const all = new Set([...changed.articles, ...changed.translation]);
  return [...all].filter(n => changed.articles.has(n) !== changed.translation.has(n))
    .sort((a, b) => a - b).map(n => n === 0 ? 'Preambulum' : String(n));
}

export function commentBody(units, repo, serverUrl = 'https://github.com') {
  if (!units.length) {
    return `${MARKER}\nA fájllista alapján már nincs csak az egyik nyelvi változatot érintő cikk. ` +
      'A needs-sync címkét levettük. A tartalmi egyezést továbbra is kétnyelvű ellenőrzés igazolja; ' +
      'a gépi ellenőrzés önmagában nem tanúsítja a fordítás pontosságát.';
  }
  return `${MARKER}\nKöszönjük a javaslatot!\n\n` +
    `Ez a módosítás jelenleg csak az egyik nyelvi változatot érinti itt: **${units.join(', ')}**. ` +
    'Magyarul vagy angolul is bátran tehetsz javaslatot; nem kell lefordítanod a másik nyelvre. ' +
    'A szerkesztő az elfogadott módosítás után összehangolja a két szöveg jogi tartalmát, ' +
    'és rögzíti, melyik szövegváltozatot ellenőrizte.\n\n' +
    `Részletek: [hozzájárulási útmutató](${serverUrl}/${repo}/blob/main/CONTRIBUTING.md).`;
}

export async function syncGuard({ api, repo, pr, serverUrl }) {
  if (!/^[\w.-]+\/[\w.-]+$/.test(repo) || !/^[1-9]\d*$/.test(String(pr))) {
    throw new Error('Invalid repository or pull request identifier');
  }
  const base = `/repos/${repo}`;
  const pull = await api('GET', `${base}/pulls/${pr}`);
  if (pull.changed_files > 3000) throw new Error('PR exceeds the REST file-list limit; manual sync review required');
  const files = await api.paginate(`${base}/pulls/${pr}/files`);
  if (files.length !== pull.changed_files) throw new Error('Incomplete or changing PR file list; retry before changing labels');
  const units = analyzeFiles(files);
  const labels = pull.labels.map(label => typeof label === 'string' ? label : label.name);
  const comments = await api.paginate(`${base}/issues/${pr}/comments`);
  // An arbitrary contributor cannot impersonate the guard with the marker alone.
  const existing = comments.find(comment => comment.user?.login === BOT && comment.body?.includes(MARKER));

  if (units.length) {
    if (!labels.includes(LABEL)) {
      const available = await api.paginate(`${base}/labels`);
      if (!available.some(label => label.name === LABEL)) {
        try {
          await api('POST', `${base}/labels`, {
            name: LABEL, color: 'D93F0B', description: 'A két nyelvi változat összehangolásra vár',
          });
        } catch (error) {
          // Concurrent PR jobs may both create the shared repository label.
          if (error.status !== 422 || !error.details?.errors?.some(item => item.code === 'already_exists')) throw error;
        }
      }
      await api('POST', `${base}/issues/${pr}/labels`, { labels: [LABEL] });
    }
  } else if (labels.includes(LABEL)) {
    await api('DELETE', `${base}/issues/${pr}/labels/${LABEL}`);
  }

  if (units.length || existing) {
    const body = commentBody(units, repo, serverUrl);
    if (existing && existing.body !== body) {
      await api('PATCH', `${base}/issues/comments/${existing.id}`, { body });
    } else if (!existing) {
      await api('POST', `${base}/issues/${pr}/comments`, { body });
    }
  }
  return { units };
}

export function githubApi(token, apiUrl = 'https://api.github.com') {
  async function api(method, path, body) {
    const response = await fetch(apiUrl + path, {
      method,
      headers: {
        Accept: 'application/vnd.github+json', Authorization: `Bearer ${token}`,
        'X-GitHub-Api-Version': '2022-11-28', ...(body ? { 'Content-Type': 'application/json' } : {}),
      },
      ...(body ? { body: JSON.stringify(body) } : {}),
    });
    const data = response.status === 204 ? null : await response.json();
    if (!response.ok) {
      const error = new Error(`GitHub API ${method} failed (${response.status})`);
      error.status = response.status;
      error.details = data;
      throw error;
    }
    return data;
  }
  api.paginate = async path => {
    const all = [];
    for (let page = 1; ; page += 1) {
      const items = await api('GET', `${path}?per_page=100&page=${page}`);
      if (!Array.isArray(items)) throw new Error('Expected a paginated array from GitHub');
      all.push(...items);
      if (items.length < 100) return all;
    }
  };
  return api;
}

if (process.argv[1] && import.meta.url === pathToFileURL(process.argv[1]).href) {
  const { GH_TOKEN, REPO, PR, GITHUB_API_URL, GITHUB_SERVER_URL } = process.env;
  if (!GH_TOKEN) throw new Error('GH_TOKEN is required');
  const result = await syncGuard({ api: githubApi(GH_TOKEN, GITHUB_API_URL), repo: REPO, pr: PR, serverUrl: GITHUB_SERVER_URL });
  console.log(result.units.length ? `Language sync review needed: ${result.units.join(', ')}` : 'No one-language article changes.');
}

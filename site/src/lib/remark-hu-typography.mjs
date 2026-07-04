/**
 * Hungarian legal-typographic joins: an article/paragraph ordinal must not
 * be separated from its noun at a line break ("37. cikk", "77. cikk (5)
 * bekezdés"). Replaces the joining space with U+00A0 in plain text nodes;
 * code and inlineCode are left untouched. Presentation-only: browsers treat
 * NBSP as a space for find-in-page.
 */
const JOIN = /(\d\.|\(\d+\))[ \t]+(cikk\w*|bekezdés\w*|§)/g;

function walk(node) {
  if (node.type === 'code' || node.type === 'inlineCode') return;
  if (node.type === 'text') {
    node.value = node.value.replace(JOIN, '$1\u00A0$2');
    return;
  }
  if (node.children) node.children.forEach(walk);
}

export default function remarkHuTypography() {
  return (tree) => walk(tree);
}

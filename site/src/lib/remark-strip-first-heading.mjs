/**
 * Remove the very first node of a Markdown document if it is a heading.
 * Article/translation bodies open with `## N. cikk — Title`; the site renders
 * that title itself, so the in-body heading would otherwise duplicate it.
 * Only the leading heading is removed — headings later in a body are kept.
 */
export default function remarkStripFirstHeading() {
  return (tree) => {
    if (tree.children && tree.children.length > 0 && tree.children[0].type === 'heading') {
      tree.children.shift();
    }
  };
}

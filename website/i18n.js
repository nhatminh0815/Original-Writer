'use strict';
// Static translation catalogs: a single small file is fetched on demand.
// Only text and known accessibility attributes are updated; markup, URLs and
// executable code are never read from a translation.
(() => {
  const root = document.documentElement;
  const nodes = [];
  const attrs = [];
  const walker = document.createTreeWalker(document.body, NodeFilter.SHOW_TEXT, {
    acceptNode(node) {
      if (!node.nodeValue.trim() || node.parentElement.closest('script,style,select,.language-option,#direct-links li,.brand,.footer-wordmark,#header-language-code,#selected-language,#agent-name,#agent-path'))
        return NodeFilter.FILTER_REJECT;
      return NodeFilter.FILTER_ACCEPT;
    }
  });
  while (walker.nextNode()) {
    const node = walker.currentNode;
    nodes.push([node, node.nodeValue]);
  }
  for (const element of document.querySelectorAll('[title],[aria-label],[placeholder],meta[name="description"],meta[property="og:title"],meta[property="og:description"]')) {
    for (const attribute of ['title','aria-label','placeholder','content']) {
      if (element.hasAttribute(attribute)) attrs.push([element, attribute, element.getAttribute(attribute)]);
    }
  }
  const originalTitle = document.title;
  const cache = new Map();
  let catalog = {};
  let sequence = 0;
  let current = 'en-us';
  const rtl = new Set(['ar','fa','he','ur','ps','sd']);
  const interpolate = (value, replacements) => value.replace(/\{(name|text)\}/g, (match, key) =>
    Object.prototype.hasOwnProperty.call(replacements, key) ? replacements[key] : match
  );
  function t(key, replacements = {}) {
    const value = typeof catalog[key] === 'string' ? catalog[key] : key;
    return interpolate(value, replacements);
  }
  function apply(code, translations) {
    catalog = translations;
    current = code;
    root.lang = code === 'en-us' ? 'en-US' : code;
    root.dir = rtl.has(code) ? 'rtl' : 'ltr';
    for (const [node, original] of nodes) {
      const key = original.trim();
      node.nodeValue = original.replace(key, () => t(key));
    }
    for (const [element, attribute, original] of attrs) element.setAttribute(attribute, t(original));
    document.title = t(originalTitle);
  }
  // Existing on-page controls call translated dynamic copy after static
  // content is updated. Stale fetches cannot overwrite a more recent choice.
  async function change(code) {
    const id = ++sequence;
    const message = document.getElementById('locale-message');
    try {
      let translations = {};
      if (code !== 'en' && code !== 'en-us') {
        if (!/^[a-z]{2,3}(?:-[a-z]{2})?$/.test(code)) throw new Error('Invalid language code');
        if (cache.has(code)) {
          translations = cache.get(code);
        } else {
          const response = await fetch('i18n/' + code + '.json');
          if (!response.ok) throw new Error('Missing translation');
          translations = await response.json();
          if (!translations || Array.isArray(translations) || typeof translations !== 'object') throw new Error('Invalid translation');
          cache.set(code, translations);
        }
      }
      if (id !== sequence) return false;
      apply(code, translations);
      message.hidden = true;
      return true;
    } catch (_) {
      if (id !== sequence) return false;
      apply('en-us', {});
      message.textContent = t('Website translation could not be loaded. English is shown.');
      message.hidden = false;
      return true;
    }
  }
  window.OWLocale = {t, change, get language() { return current; }};
})();

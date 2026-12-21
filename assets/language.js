// Only the neutral home gateway redirects. Explicit language URLs stay explicit.
(() => {
  function selectLanguage(locales) {
    for (const locale of locales) {
      const code = locale.toLowerCase().replaceAll('_', '-');
      if (code === 'zh' || code.startsWith('zh-')) {
        if (code.includes('hans') || /(?:^|-)(cn|sg|my)(?:-|$)/.test(code)) return 'zh-hans';
        return 'zh-hant';
      }
      if (/^en(?:-|$)/.test(code)) return 'en';
      if (/^ja(?:-|$)/.test(code)) return 'ja';
      if (/^ko(?:-|$)/.test(code)) return 'ko';
    }
    return 'en';
  }
  const language = selectLanguage(navigator.languages?.length ? navigator.languages : [navigator.language || 'en']);
  location.replace(`/tidyhamster/${language}/index.html`);
})();

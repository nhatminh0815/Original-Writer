'use strict';
const t = window.OWLocale.t;
const themeControl = document.getElementById('theme-control');
const themeInputs = Array.from(themeControl.querySelectorAll('input[name="theme"]'));
const themeMedia = matchMedia('(prefers-color-scheme: dark)');
let themePreference = 'system';
try {
  const saved = localStorage.getItem('original-writer-theme');
  if (['light', 'dark', 'system'].includes(saved)) themePreference = saved;
} catch (_) {}
function applyTheme() {
  const dark = themePreference === 'dark' || (themePreference === 'system' && themeMedia.matches);
  document.documentElement.dataset.theme = dark ? 'dark' : 'light';
  themeInputs.forEach(input => input.checked = input.value === themePreference);
}
themeControl.addEventListener('change', event => {
  if (event.target.name !== 'theme') return;
  themePreference = event.target.value;
  try { localStorage.setItem('original-writer-theme', themePreference); } catch (_) {}
  applyTheme();
});
themeMedia.addEventListener('change', applyTheme);
applyTheme();
themeControl.hidden = false;

// Keep the section links useful without turning the document into application tabs.
const nav = document.querySelector('.nav');
const navAnchors = Array.from(nav.querySelectorAll('.navlinks a[href^="#"]'));
let currentNavLink = null;
function updateCurrentSection() {
  const threshold = Math.max(nav.getBoundingClientRect().bottom + 32, 32);
  const passed = navAnchors.map(link => ({
    link, section: document.getElementById(link.hash.slice(1))
  })).filter(item => item.section && item.section.getBoundingClientRect().top <= threshold)
    .sort((a, b) => b.section.getBoundingClientRect().top - a.section.getBoundingClientRect().top);
  const nextLink = passed[0]?.link || null;
  if (nextLink === currentNavLink) return;
  currentNavLink = nextLink;
  navAnchors.forEach(link => {
    if (currentNavLink === link) link.setAttribute('aria-current', 'location');
    else link.removeAttribute('aria-current');
  });
}
let scrollFrame = 0;
window.addEventListener('scroll', () => {
  if (!scrollFrame) scrollFrame = requestAnimationFrame(() => { scrollFrame = 0; updateCurrentSection(); });
}, {passive:true});
window.addEventListener('resize', updateCurrentSection);
updateCurrentSection();

const language = document.getElementById('language');
const download = document.getElementById('download');
const picker = document.querySelector('.picker');
const headerPicker = document.getElementById('header-language');
const pickerMenu = picker.querySelector('.picker-menu');
const selectedLanguage = document.getElementById('selected-language');
const headerFlag = document.getElementById('header-flag');
const headerCode = document.getElementById('header-language-code');
const headerSummary = headerPicker.querySelector('summary');
const search = document.getElementById('language-search');
const languageOptions = Array.from(document.querySelectorAll('.language-option'));
const directLinks = Array.from(document.querySelectorAll('#direct-links a[data-code]'));
const status = document.getElementById('edition-status');
const noResults = document.querySelector('.no-results');
// Fixed build-time asset URLs; DOM, storage and query values only select a known key.
// Synchronization with all packaged editions is checked by test_install_site.py.
const editionAssets = Object.freeze({
  "en": ["downloads/authentic-ai-en.zip","flags/gb.png"],
  "en-us": ["downloads/authentic-ai-en.zip","flags/us.svg"],
  "bg": ["downloads/authentic-ai-bg.zip","flags/bg.png"],
  "hr": ["downloads/authentic-ai-hr.zip","flags/hr.png"],
  "cs": ["downloads/authentic-ai-cs.zip","flags/cz.png"],
  "da": ["downloads/authentic-ai-da.zip","flags/dk.png"],
  "nl": ["downloads/authentic-ai-nl.zip","flags/nl.png"],
  "et": ["downloads/authentic-ai-et.zip","flags/ee.png"],
  "fi": ["downloads/authentic-ai-fi.zip","flags/fi.png"],
  "fr": ["downloads/authentic-ai-fr.zip","flags/fr.png"],
  "de": ["downloads/authentic-ai-de.zip","flags/de.png"],
  "el": ["downloads/authentic-ai-el.zip","flags/gr.png"],
  "hu": ["downloads/authentic-ai-hu.zip","flags/hu.png"],
  "ga": ["downloads/authentic-ai-ga.zip","flags/ie.png"],
  "it": ["downloads/authentic-ai-it.zip","flags/it.png"],
  "lv": ["downloads/authentic-ai-lv.zip","flags/lv.png"],
  "lt": ["downloads/authentic-ai-lt.zip","flags/lt.png"],
  "mt": ["downloads/authentic-ai-mt.zip","flags/mt.png"],
  "pl": ["downloads/authentic-ai-pl.zip","flags/pl.png"],
  "pt": ["downloads/authentic-ai-pt.zip","flags/pt.png"],
  "ro": ["downloads/authentic-ai-ro.zip","flags/ro.png"],
  "sk": ["downloads/authentic-ai-sk.zip","flags/sk.png"],
  "sl": ["downloads/authentic-ai-sl.zip","flags/si.png"],
  "es": ["downloads/authentic-ai-es.zip","flags/es.png"],
  "sv": ["downloads/authentic-ai-sv.zip","flags/se.png"],
  "hi": ["downloads/authentic-ai-hi.zip","flags/in.png"],
  "ar": ["downloads/authentic-ai-ar.zip","flags/sa.png"],
  "zh-cn": ["downloads/authentic-ai-zh-cn.zip","flags/cn.png"],
  "ja": ["downloads/authentic-ai-ja.zip","flags/jp.png"],
  "vi": ["downloads/authentic-ai-vi.zip","flags/vn.png"],
  "ko": ["downloads/authentic-ai-ko.zip","flags/kr.svg"],
  "zh-tw": ["downloads/authentic-ai-zh-tw.zip","flags/tw.svg"],
  "th": ["downloads/authentic-ai-th.zip","flags/th.svg"],
  "id": ["downloads/authentic-ai-id.zip","flags/id.svg"],
  "ms": ["downloads/authentic-ai-ms.zip","flags/my.svg"],
  "fil": ["downloads/authentic-ai-fil.zip","flags/ph.svg"],
  "bn": ["downloads/authentic-ai-bn.zip","flags/bd.svg"],
  "ur": ["downloads/authentic-ai-ur.zip","flags/pk.svg"],
  "fa": ["downloads/authentic-ai-fa.zip","flags/ir.svg"],
  "tr": ["downloads/authentic-ai-tr.zip","flags/tr.svg"],
  "he": ["downloads/authentic-ai-he.zip","flags/il.svg"],
  "ta": ["downloads/authentic-ai-ta.zip","flags/in.png"],
  "te": ["downloads/authentic-ai-te.zip","flags/in.png"],
  "ne": ["downloads/authentic-ai-ne.zip","flags/np.svg"],
  "si": ["downloads/authentic-ai-si.zip","flags/lk.svg"],
  "km": ["downloads/authentic-ai-km.zip","flags/kh.svg"],
  "lo": ["downloads/authentic-ai-lo.zip","flags/la.svg"],
  "my": ["downloads/authentic-ai-my.zip","flags/mm.svg"],
  "mn": ["downloads/authentic-ai-mn.zip","flags/mn.svg"],
  "kk": ["downloads/authentic-ai-kk.zip","flags/kz.svg"],
  "uz": ["downloads/authentic-ai-uz.zip","flags/uz.svg"],
  "ky": ["downloads/authentic-ai-ky.zip","flags/kg.svg"],
  "tg": ["downloads/authentic-ai-tg.zip","flags/tj.svg"],
  "tk": ["downloads/authentic-ai-tk.zip","flags/tm.svg"],
  "az": ["downloads/authentic-ai-az.zip","flags/az.svg"],
  "hy": ["downloads/authentic-ai-hy.zip","flags/am.svg"],
  "ka": ["downloads/authentic-ai-ka.zip","flags/ge.svg"],
  "ru": ["downloads/authentic-ai-ru.zip","flags/ru.svg"],
  "ps": ["downloads/authentic-ai-ps.zip","flags/af.svg"],
  "mr": ["downloads/authentic-ai-mr.zip","flags/in.png"],
  "gu": ["downloads/authentic-ai-gu.zip","flags/in.png"],
  "kn": ["downloads/authentic-ai-kn.zip","flags/in.png"],
  "ml": ["downloads/authentic-ai-ml.zip","flags/in.png"],
  "pa": ["downloads/authentic-ai-pa.zip","flags/in.png"],
  "or": ["downloads/authentic-ai-or.zip","flags/in.png"],
  "as": ["downloads/authentic-ai-as.zip","flags/in.png"],
  "tet": ["downloads/authentic-ai-tet.zip","flags/tl.svg"],
  "sd": ["downloads/authentic-ai-sd.zip","flags/pk.svg"],
  "ku": ["downloads/authentic-ai-ku.zip","flags/iq.svg"]
});
const codes = Object.keys(editionAssets);
const safeEdition = code => Object.hasOwn(editionAssets, code) ? code : 'en';
let activePicker = picker;
const preferred = navigator.language.toLowerCase();
const match = codes.includes(preferred) ? preferred :
  (preferred.startsWith('zh') ? (/(hant|tw|hk|mo)/.test(preferred) ? 'zh-tw' : 'zh-cn') : preferred.split('-')[0]);
if (codes.includes(match)) language.value = match;
try {
  const savedLanguage = localStorage.getItem('original-writer-language');
  if (codes.includes(savedLanguage)) language.value = savedLanguage;
} catch (_) {}
// An explicit URL language is shareable and works even when storage is denied.
try {
  const requested = new URL(location.href).searchParams.get('lang');
  if (codes.includes(requested)) language.value = requested;
} catch (_) {}
// Use the browser's locale data instead of bundling thousands of translated labels.
const tetumLanguageNames = Object.freeze({
  en:"Inglés","en-us":"Inglés",bg:"Búlgaru",hr:"Kroata",cs:"Txeku",da:"Dinamarkés",nl:"Olandés",et:"Estóniu",fi:"Finlandés",fr:"Fransés",de:"Alemán",el:"Gregu",hu:"Húngaru",ga:"Irlandés",it:"Italianu",lv:"Letón",lt:"Lituanu",mt:"Maltés",pl:"Poláku",pt:"Portugés",ro:"Romenu",sk:"Eslovaku",sl:"Eslovenu",es:"Espanhol",sv:"Sueku",hi:"Hindi",ar:"Árabe","zh-cn":"Xinés simplifikadu",ja:"Japonés",vi:"Vietnamita",ko:"Koreanu","zh-tw":"Xinés tradisionál",th:"Tailandés",id:"Indonéziu",ms:"Melaiu",fil:"Filipinu",bn:"Bengali",ur:"Urdu",fa:"Persa",tr:"Turku",he:"Ebraiku",ta:"Tamil",te:"Telugu",ne:"Nepalés",si:"Sinhala",km:"Khmer",lo:"Lao",my:"Birmanés",mn:"Mongol",kk:"Kazak",uz:"Uzbek",ky:"Kirgiz",tg:"Tajik",tk:"Turkmen",az:"Azeri",hy:"Arméniu",ka:"Jeorjianu",ru:"Rusu",ps:"Pashtu",mr:"Marathi",gu:"Gujarati",kn:"Kannada",ml:"Malayalam",pa:"Punjabi",or:"Odia",as:"Assamés",tet:"Tetun",sd:"Sindhi",ku:"Kurdu (Kurmanji)"
});
function updateLanguageNames() {
  const locale = window.OWLocale.language;
  let names, regions;
  try {
    names = new Intl.DisplayNames([locale, 'en'], {type:'language', languageDisplay:'standard', fallback:'none'});
    regions = new Intl.DisplayNames([locale, 'en'], {type:'region', fallback:'none'});
  } catch (_) {}
  for (const option of languageOptions) {
    const code = safeEdition(option.dataset.code);
    const english = code === 'en' || code === 'en-us';
    const nameCode = english ? 'en' : ({'zh-cn':'zh-Hans','zh-tw':'zh-Hant','ku':'kmr'}[code] || code);
    let name = locale === 'tet' ? tetumLanguageNames[code] : (names?.of(nameCode) || (locale === 'tg' && code === 'tet' ? 'тетум' : option.dataset.name));
    if (english) {
      const region = code === 'en-us' ? 'US' : 'GB';
      const suffix = locale === 'tet' ? (region === 'GB' ? 'Reinu Unidu' : 'Estadus Unidus') : locale.startsWith('en') ? (region === 'GB' ? 'UK' : 'US') : (regions?.of(region) || region);
      name += ' (' + suffix + ')';
    }
    const label = option.querySelector('.language-label span');
    label.textContent = name;
    const selectOption = Array.from(language.options).find(item => item.value === code);
    if (selectOption) selectOption.textContent = name;
    const link = directLinks.find(item => item.dataset.code === code);
    if (link) link.querySelector('span').textContent = name;
  }
}
function syncPicker() {
  const code = safeEdition(language.value);
  language.value = code;
  const selected = languageOptions.find(option => option.dataset.code === code);
  const name = language.selectedOptions[0]?.textContent || code;
  const [downloadPath, flagSrc] = editionAssets[code];
  selectedLanguage.textContent = name;
  document.getElementById('selected-flag').src = flagSrc;
  headerFlag.src = flagSrc;
  headerCode.textContent = code === 'en-us' ? 'EN' : code.toUpperCase();
  headerSummary.setAttribute('aria-label', t('Select language edition: {name}', {name}));
  headerSummary.title = t('Language edition: {name}', {name});
  download.href = downloadPath;
  status.textContent = name + ' · ' + (selected?.dataset.starter === 'true'
    ? t('Localized quickstart; shared references in English.') : t('Language edition; shared guidance may be in English.'));
  languageOptions.forEach(option => option.setAttribute('aria-pressed', String(option === selected)));
}
async function localizePage() {
  const selectedCode = safeEdition(language.value);
  if (await window.OWLocale.change(selectedCode)) {
    if (language.value !== selectedCode) return;
    updateLanguageNames();
    syncPicker();
    setExampleStage(example.dataset.stage, false);
    showAgent(agentPicker.querySelector('input:checked').value);
    document.querySelectorAll('.copy-control').forEach(button => {
      button.querySelector('span').textContent = t('Copy');
      delete button.dataset.copied;
    });
    updateCurrentSection();
  }
}
function saveLanguage() {
  try { localStorage.setItem('original-writer-language', safeEdition(language.value)); } catch (_) {}
  try {
    const url = new URL(location.href);
    url.searchParams.set('lang', safeEdition(language.value));
    history.replaceState(null, '', url.href);
  } catch (_) {}
}
function closePicker() {
  activePicker.open = false;
  activePicker.querySelector('summary').focus();
}
function resetFilter() {
  search.value = '';
  languageOptions.forEach(option => option.hidden = false);
  noResults.hidden = true;
}
languageOptions.forEach(option => option.addEventListener('click', () => {
  language.value = safeEdition(option.dataset.code);
  syncPicker();
  saveLanguage();
  closePicker();
  void localizePage();
}));
search.addEventListener('input', () => {
  const query = search.value.trim().toLocaleLowerCase();
  languageOptions.forEach(option => {
    const searchable = (option.textContent + ' ' + option.dataset.name + ' ' + option.dataset.search + ' ' + option.dataset.code).toLocaleLowerCase();
    option.hidden = !searchable.includes(query);
  });
  noResults.hidden = languageOptions.some(option => !option.hidden);
});
function visibleOptions() { return languageOptions.filter(option => !option.hidden); }
for (const control of [picker, headerPicker]) {
  control.addEventListener('keydown', event => {
    if (event.key === 'Escape' && control.open) { event.preventDefault(); closePicker(); }
    if (!control.open || !['ArrowDown', 'ArrowUp'].includes(event.key)) return;
    const visible = visibleOptions();
    if (!visible.length) return;
    const index = visible.indexOf(document.activeElement);
    const next = event.key === 'ArrowDown' ? Math.min(index + 1, visible.length - 1) : index <= 0 ? 0 : index - 1;
    event.preventDefault();
    visible[next].focus();
  });
  control.addEventListener('toggle', () => {
    if (control.open) {
      const other = control === picker ? headerPicker : picker;
      activePicker = control;
      other.open = false;
      control.appendChild(pickerMenu);
      resetFilter();
      search.focus();
    } else if (activePicker === control) {
      resetFilter();
    }
  });
}
search.addEventListener('keydown', event => {
  if (event.key === 'Enter' && visibleOptions().length === 1) {
    event.preventDefault();
    visibleOptions()[0].click();
  }
});
document.addEventListener('click', event => {
  if (activePicker.open && !activePicker.contains(event.target)) activePicker.open = false;
});
language.addEventListener('change', () => { syncPicker(); saveLanguage(); void localizePage(); });
updateLanguageNames();
syncPicker();
language.hidden = true;
picker.hidden = false;
headerPicker.hidden = false;
document.querySelector('.installer-ui').hidden = false;

// The editorial example is a three-stage illustration, not a live model call.
const example = document.getElementById('example');
const replay = document.getElementById('replay-edit');
const replayStatus = document.getElementById('replay-status');
const stageControls = document.querySelector('.example-stages');
const stageInputs = Array.from(stageControls.querySelectorAll('input[name="example-stage"]'));
const noteTitle = document.getElementById('example-note-title');
const noteText = document.getElementById('example-note-text');
const reducedMotion = matchMedia('(prefers-reduced-motion: reduce)');
const exampleStages = {
  draft: {title:'Read the draft.', text:'Start with the exact words before proposing changes.'},
  audit: {title:'Keep the limitation.', text:"It tells the reader exactly what hasn't been verified."},
  revision: {title:'Preserve the meaning.', text:'The revision cuts vague wording and keeps the untested limitation.'}
};
let replayTimers = [];
let animationTimer;
function cancelReplay() {
  replayTimers.forEach(clearTimeout);
  replayTimers = [];
  clearTimeout(animationTimer);
  example.classList.remove('is-replaying');
}
function setExampleStage(value, animate = true) {
  const stage = exampleStages[value];
  if (!stage) return;
  example.dataset.stage = value;
  stageInputs.forEach(input => input.checked = input.value === value);
  noteTitle.textContent = t(stage.title);
  noteText.textContent = t(stage.text);
  replayStatus.textContent = t(value === 'draft' ? 'Draft' : value === 'audit' ? 'Audit' : 'Revision') + ': ' + t(stage.title) + ' ' + t(stage.text);
  clearTimeout(animationTimer);
  example.classList.remove('is-replaying');
  if (animate && !reducedMotion.matches) {
    void example.offsetWidth;
    example.classList.add('is-replaying');
    animationTimer = setTimeout(() => example.classList.remove('is-replaying'), 1400);
  }
}
stageControls.addEventListener('change', event => {
  if (event.target.name !== 'example-stage') return;
  cancelReplay();
  setExampleStage(event.target.value);
});
// An already-selected Audit radio must replay when clicked again.
stageControls.addEventListener('click', event => {
  if (event.target.name === 'example-stage' && event.target.value === 'audit' && example.dataset.stage === 'audit') {
    cancelReplay();
    setExampleStage('audit');
  }
});
stageControls.hidden = false;
setExampleStage('audit', false);
replay.hidden = false;
replay.addEventListener('click', () => {
  cancelReplay();
  if (reducedMotion.matches) { setExampleStage('revision', false); return; }
  setExampleStage('draft', false);
  replayTimers.push(setTimeout(() => setExampleStage('audit'), 440));
  replayTimers.push(setTimeout(() => setExampleStage('revision'), 1900));
});
reducedMotion.addEventListener('change', () => {
  if (reducedMotion.matches) cancelReplay();
});

// Installation choices use real radio inputs, with a complete no-script directory list.
const agentPicker = document.querySelector('.agent-picker');
const agents = {
  codex: {name:'Codex', path:'~/.agents/skills/'},
  claude: {name:'Claude Code', path:'~/.claude/skills/'},
  gemini: {name:'Gemini CLI', path:'~/.agents/skills/'},
  copilot: {name:'GitHub Copilot', path:'~/.copilot/skills/'},
  cursor: {name:'Cursor', path:'~/.cursor/skills/'}
};
function showAgent(value) {
  const agent = agents[value];
  if (!agent) return;
  document.getElementById('agent-name').textContent = agent.name;
  document.getElementById('agent-path').textContent = agent.path;
  const button = document.querySelector('[data-copy=agent-path]');
  delete button.dataset.copied;
  button.querySelector('span').textContent = t('Copy');
}
agentPicker.addEventListener('change', event => {
  if (event.target.name === 'agent') showAgent(event.target.value);
});
showAgent(agentPicker.querySelector('input:checked').value);
document.querySelector('.all-agents').open = false;
agentPicker.hidden = false;

// Only explicit user clicks copy text. No automatic copy or storage.
const copyStatus = document.getElementById('copy-status');
document.querySelectorAll('.copy-control').forEach(button => {
  if (!navigator.clipboard || typeof navigator.clipboard.writeText !== 'function') return;
  button.hidden = false;
  let reset;
  button.addEventListener('click', async () => {
    const source = document.getElementById(button.dataset.copy);
    if (!source) return;
    clearTimeout(reset);
    try {
      await navigator.clipboard.writeText(source.textContent);
      button.dataset.copied = 'true';
      button.querySelector('span').textContent = t('Copied');
      copyStatus.textContent = t('Copied: {text}', {text:source.textContent});
    } catch (_) {
      button.querySelector('span').textContent = t('Retry');
      button.dataset.copied = 'false';
      copyStatus.textContent = t('Could not copy. Select the text manually.');
    }
    reset = setTimeout(() => {
      button.querySelector('span').textContent = t('Copy');
      delete button.dataset.copied;
    }, 1700);
  });
});

// Animate each lower section once, only as it enters the viewport. All text is
// readable without JavaScript and when reduced motion is enabled.
if (!reducedMotion.matches && 'IntersectionObserver' in window) {
  const observer = new IntersectionObserver(entries => {
    entries.forEach(entry => {
      if (entry.isIntersecting) {
        if (!reducedMotion.matches) entry.target.classList.add('arrived');
        observer.unobserve(entry.target);
      }
    });
  }, {threshold:.15});
  document.querySelectorAll('[data-appear]').forEach(element => observer.observe(element));
  reducedMotion.addEventListener('change', () => { if (reducedMotion.matches) observer.disconnect(); });
}

// Apply the saved language after all interactive controls are initialized.
void localizePage();

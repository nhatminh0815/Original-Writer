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
const optionSearch = languageOptions.map(option =>
  (option.textContent + ' ' + option.dataset.search).toLocaleLowerCase());
const status = document.getElementById('edition-status');
const noResults = document.querySelector('.no-results');
const codes = Array.from(language.options, option => option.value);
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
function syncPicker() {
  const selected = languageOptions.find(option => option.dataset.code === language.value);
  const name = language.selectedOptions[0].textContent;
  const flagSrc = selected.querySelector('img').getAttribute('src');
  selectedLanguage.textContent = name;
  document.getElementById('selected-flag').src = flagSrc;
  headerFlag.src = flagSrc;
  headerCode.textContent = language.value.toUpperCase();
  headerSummary.setAttribute('aria-label', t('Select language edition: {name}', {name}));
  headerSummary.title = t('Language edition: {name}', {name});
  download.href = 'downloads/authentic-ai-' + language.value + '.zip';
  status.textContent = name + ' · ' + (selected.dataset.starter === 'true'
    ? t('Localized quickstart; shared references in English.') : t('Language edition; shared guidance may be in English.'));
  languageOptions.forEach(option => option.setAttribute('aria-pressed', String(option === selected)));
}
async function localizePage() {
  const selectedCode = language.value;
  if (await window.OWLocale.change(selectedCode)) {
    if (language.value !== selectedCode) return;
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
  try { localStorage.setItem('original-writer-language', language.value); } catch (_) {}
  try {
    const url = new URL(location.href);
    url.searchParams.set('lang', language.value);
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
  language.value = option.dataset.code;
  syncPicker();
  saveLanguage();
  closePicker();
  void localizePage();
}));
search.addEventListener('input', () => {
  const query = search.value.trim().toLocaleLowerCase();
  languageOptions.forEach((option, index) => {
    option.hidden = !optionSearch[index].includes(query);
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
    animationTimer = setTimeout(() => example.classList.remove('is-replaying'), 950);
  }
}
stageControls.addEventListener('change', event => {
  if (event.target.name !== 'example-stage') return;
  cancelReplay();
  setExampleStage(event.target.value);
});
stageControls.hidden = false;
setExampleStage('audit', false);
replay.hidden = false;
replay.addEventListener('click', () => {
  cancelReplay();
  if (reducedMotion.matches) { setExampleStage('revision', false); return; }
  setExampleStage('draft', false);
  replayTimers.push(setTimeout(() => setExampleStage('audit'), 440));
  replayTimers.push(setTimeout(() => setExampleStage('revision'), 1250));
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

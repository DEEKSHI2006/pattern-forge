/**
 * PatternForge - Frontend JavaScript
 * Comprehensive UI with all 10 features
 */

// ==================== CONSTANTS ====================
const LANG_NAMES = {
  python: 'Python',
  java: 'Java',
  cpp: 'C++',
  javascript: 'JavaScript'
};

const LANG_EXT = {
  python: 'py',
  java: 'java',
  cpp: 'cpp',
  javascript: 'js'
};

// ==================== STATE ====================
let patternExamples = {};
let currentCode = '';
let currentPattern = '';
let currentChallenge = null;
let challengeTimer = null;
let challengeSeconds = 0;
let canvasData = [];
let userProgress = loadProgress();

// ==================== TAB NAVIGATION ====================
function switchTab(tabName) {
  // Update tab buttons
  document.querySelectorAll('.nav-tab').forEach(tab => {
    tab.classList.remove('active');
    if (tab.dataset.tab === tabName) {
      tab.classList.add('active');
    }
  });
  
  // Update tab content
  document.querySelectorAll('.tab-content').forEach(content => {
    content.classList.remove('active');
  });
  document.getElementById(`tab-${tabName}`).classList.add('active');
  
  // Initialize tab-specific content
  if (tabName === 'canvas') {
    initCanvas();
  } else if (tabName === 'challenge') {
    loadStats();
  }
}

// ==================== THEME TOGGLE ====================
function toggleTheme() {
  const body = document.body;
  const icon = document.getElementById('theme-icon');
  
  if (body.dataset.theme === 'dark') {
    body.dataset.theme = 'light';
    icon.className = 'fas fa-sun';
    localStorage.setItem('theme', 'light');
  } else {
    body.dataset.theme = 'dark';
    icon.className = 'fas fa-moon';
    localStorage.setItem('theme', 'dark');
  }
}

function loadTheme() {
  const savedTheme = localStorage.getItem('theme') || 'dark';
  document.body.dataset.theme = savedTheme;
  document.getElementById('theme-icon').className = savedTheme === 'dark' ? 'fas fa-moon' : 'fas fa-sun';
}

// ==================== LIVE PREVIEW ====================
function livePreview() {
  const pattern = document.getElementById('pattern').value;
  const previewEl = document.getElementById('live-preview');
  const statusEl = document.getElementById('preview-status');
  
  if (!pattern.trim()) {
    previewEl.textContent = 'Your pattern preview will appear here';
    statusEl.textContent = 'Waiting for input...';
    return;
  }
  
  const lines = pattern.split('\n');
  const rows = lines.length;
  const maxCols = Math.max(...lines.map(l => l.length));
  
  previewEl.textContent = pattern;
  statusEl.textContent = `${rows} rows × ${maxCols} cols`;
  currentPattern = pattern;
}

// ==================== GENERATE CODE ====================
async function generate() {
  const pattern = document.getElementById('pattern').value;
  const language = document.getElementById('language').value;
  const outputEl = document.getElementById('output');
  
  if (!pattern.trim()) {
    showToast('Please enter a pattern first', true);
    return;
  }
  
  outputEl.innerHTML = '<div class="loading"><span></span><span></span><span></span></div> Generating...';
  updateLangBadge(language);
  
  try {
    const response = await fetch('/generate', {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ pattern, language })
    });
    
    const data = await response.json();
    
    if (data.error) {
      showToast(data.error, true);
      outputEl.innerHTML = `<code style="color: var(--error);">// ${data.error}</code>`;
      return;
    }
    
    currentCode = data.code;
    currentPattern = pattern;
    
    outputEl.innerHTML = formatCode(data.code);
    
    document.getElementById('pattern-meta').innerHTML = 
      `<span>${data.pattern_name}</span> • <span>${data.rows} rows</span>`;
    
    document.getElementById('explanation').textContent = data.explanation;
    showDetailedInfo(data);
    
    // Save to history
    saveToHistory(pattern, data.pattern_name, language);
    
    // Update progress
    updateProgress('pattern_generated');
    
  } catch (error) {
    showToast('Failed to generate code', true);
    console.error('Error:', error);
  }
}

// ==================== RUN CODE ====================
async function runCode() {
  if (!currentCode) {
    showToast('Generate code first', true);
    return;
  }
  
  const language = document.getElementById('language').value;
  
  if (language !== 'python') {
    showToast('Code execution only supports Python', true);
    return;
  }
  
  const resultContainer = document.getElementById('output-result-container');
  const resultEl = document.getElementById('output-result');
  
  resultContainer.style.display = 'block';
  resultEl.textContent = 'Running...';
  
  try {
    const response = await fetch('/api/execute', {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ code: currentCode })
    });
    
    const data = await response.json();
    
    if (data.error) {
      resultEl.style.color = 'var(--error)';
      resultEl.textContent = `Error: ${data.error}`;
    } else {
      resultEl.style.color = 'var(--success)';
      resultEl.textContent = data.output || '(No output)';
    }
  } catch (error) {
    resultEl.style.color = 'var(--error)';
    resultEl.textContent = 'Execution failed';
  }
}

function clearOutput() {
  document.getElementById('output-result-container').style.display = 'none';
  document.getElementById('output-result').textContent = '';
}

// ==================== DOWNLOAD CODE ====================
async function downloadCode() {
  if (!currentCode) {
    showToast('Generate code first', true);
    return;
  }
  
  const language = document.getElementById('language').value;
  const ext = LANG_EXT[language] || 'txt';
  const filename = `pattern.${ext}`;
  
  const blob = new Blob([currentCode], { type: 'text/plain' });
  const url = URL.createObjectURL(blob);
  
  const a = document.createElement('a');
  a.href = url;
  a.download = filename;
  document.body.appendChild(a);
  a.click();
  document.body.removeChild(a);
  URL.revokeObjectURL(url);
  
  showToast(`Downloaded ${filename}`);
}

// ==================== SHARE CODE ====================
function shareCode() {
  if (!currentCode) {
    showToast('Generate code first', true);
    return;
  }
  
  // Create shareable data
  const shareData = btoa(JSON.stringify({
    pattern: currentPattern,
    language: document.getElementById('language').value
  }));
  
  const shareLink = `${window.location.origin}?share=${shareData}`;
  
  document.getElementById('share-link').value = shareLink;
  document.getElementById('share-modal').classList.add('active');
}

function copyShareLink() {
  const input = document.getElementById('share-link');
  input.select();
  navigator.clipboard.writeText(input.value);
  showToast('Link copied!');
  closeModal('share-modal');
}

// ==================== VARIATIONS ====================
async function showVariations() {
  if (!currentPattern.trim()) {
    showToast('Enter a pattern first', true);
    return;
  }
  
  const modal = document.getElementById('variations-modal');
  const grid = document.getElementById('variations-grid');
  
  grid.innerHTML = '<p class="loading-text">Loading variations...</p>';
  modal.classList.add('active');
  
  try {
    const response = await fetch('/api/variations', {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ pattern: currentPattern })
    });
    
    const data = await response.json();
    
    if (data.variations && data.variations.length > 0) {
      grid.innerHTML = data.variations.map((v, i) => `
        <div class="variation-card" onclick="useVariation(${i})">
          <h4>${v.name}</h4>
          <pre>${escapeHtml(v.pattern)}</pre>
        </div>
      `).join('');
      
      window.tempVariations = data.variations;
    } else {
      grid.innerHTML = '<p class="loading-text">No variations available</p>';
    }
  } catch (error) {
    grid.innerHTML = '<p class="loading-text">Failed to load variations</p>';
  }
}

function useVariation(index) {
  if (window.tempVariations && window.tempVariations[index]) {
    document.getElementById('pattern').value = window.tempVariations[index].pattern;
    livePreview();
    closeModal('variations-modal');
  }
}

// ==================== CANVAS DRAWING ====================
function initCanvas() {
  const size = parseInt(document.getElementById('grid-size').value);
  createCanvasGrid(size);
}

function updateGridSize() {
  const size = parseInt(document.getElementById('grid-size').value);
  document.getElementById('grid-size-display').textContent = `${size}x${size}`;
  createCanvasGrid(size);
}

function createCanvasGrid(size) {
  const grid = document.getElementById('canvas-grid');
  grid.innerHTML = '';
  grid.style.gridTemplateColumns = `repeat(${size}, 24px)`;
  
  canvasData = Array(size).fill(null).map(() => Array(size).fill(false));
  
  for (let i = 0; i < size; i++) {
    for (let j = 0; j < size; j++) {
      const cell = document.createElement('div');
      cell.className = 'canvas-cell';
      cell.dataset.row = i;
      cell.dataset.col = j;
      
      cell.addEventListener('mousedown', () => toggleCell(i, j, cell));
      cell.addEventListener('mouseenter', (e) => {
        if (e.buttons === 1) toggleCell(i, j, cell);
      });
      
      grid.appendChild(cell);
    }
  }
  
  updateCanvasPreview();
}

function toggleCell(row, col, cell) {
  canvasData[row][col] = !canvasData[row][col];
  cell.classList.toggle('active', canvasData[row][col]);
  updateCanvasPreview();
}

function updateCanvasPreview() {
  const symbol = document.getElementById('draw-symbol').value || '*';
  const preview = document.getElementById('canvas-pattern-preview');
  
  let pattern = '';
  for (let i = 0; i < canvasData.length; i++) {
    let line = '';
    for (let j = 0; j < canvasData[i].length; j++) {
      line += canvasData[i][j] ? symbol : ' ';
    }
    pattern += line.trimEnd() + '\n';
  }
  
  // Remove empty lines from end
  pattern = pattern.replace(/\n+$/, '');
  
  preview.textContent = pattern || '(Draw on the grid)';
}

function clearCanvas() {
  const size = canvasData.length;
  createCanvasGrid(size);
}

function generateFromCanvas() {
  const symbol = document.getElementById('draw-symbol').value || '*';
  
  let pattern = '';
  for (let i = 0; i < canvasData.length; i++) {
    let line = '';
    for (let j = 0; j < canvasData[i].length; j++) {
      line += canvasData[i][j] ? symbol : ' ';
    }
    pattern += line.trimEnd() + '\n';
  }
  
  pattern = pattern.replace(/\n+$/, '').replace(/^\n+/, '');
  
  if (!pattern.trim()) {
    showToast('Draw a pattern first', true);
    return;
  }
  
  // Switch to editor tab and populate
  document.getElementById('pattern').value = pattern;
  switchTab('editor');
  livePreview();
  generate();
}

// ==================== CHALLENGES ====================
async function loadChallenge() {
  const difficulty = document.getElementById('challenge-difficulty').value;
  
  try {
    const response = await fetch(`/api/challenge?difficulty=${difficulty}`);
    const data = await response.json();
    
    currentChallenge = data;
    
    document.getElementById('challenge-name').textContent = data.name;
    document.getElementById('challenge-difficulty-badge').textContent = data.difficulty;
    document.getElementById('challenge-difficulty-badge').className = `badge badge-${data.difficulty.toLowerCase()}`;
    document.getElementById('challenge-target-output').textContent = data.target_output;
    document.getElementById('challenge-hints').innerHTML = data.hints.map(h => `<p>💡 ${h}</p>`).join('');
    document.getElementById('challenge-code').value = '';
    document.getElementById('challenge-result').style.display = 'none';
    
    // Start timer
    startChallengeTimer();
    
  } catch (error) {
    showToast('Failed to load challenge', true);
  }
}

function startChallengeTimer() {
  if (challengeTimer) clearInterval(challengeTimer);
  challengeSeconds = 0;
  
  challengeTimer = setInterval(() => {
    challengeSeconds++;
    const mins = Math.floor(challengeSeconds / 60).toString().padStart(2, '0');
    const secs = (challengeSeconds % 60).toString().padStart(2, '0');
    document.getElementById('challenge-timer').innerHTML = `<i class="fas fa-clock"></i> ${mins}:${secs}`;
  }, 1000);
}

async function runChallengeCode() {
  const code = document.getElementById('challenge-code').value;
  
  if (!code.trim()) {
    showToast('Write some code first', true);
    return;
  }
  
  const resultDiv = document.getElementById('challenge-result');
  const outputPre = document.getElementById('challenge-user-output');
  
  resultDiv.style.display = 'block';
  outputPre.textContent = 'Running...';
  
  try {
    const response = await fetch('/api/execute', {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ code })
    });
    
    const data = await response.json();
    
    if (data.error) {
      outputPre.style.color = 'var(--error)';
      outputPre.textContent = `Error: ${data.error}`;
    } else {
      outputPre.style.color = 'var(--text-primary)';
      outputPre.textContent = data.output || '(No output)';
    }
  } catch (error) {
    outputPre.textContent = 'Execution failed';
  }
}

async function submitChallenge() {
  if (!currentChallenge) {
    showToast('Load a challenge first', true);
    return;
  }
  
  const code = document.getElementById('challenge-code').value;
  
  try {
    const response = await fetch('/api/challenge/verify', {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({
        challenge_id: currentChallenge.id,
        user_code: code
      })
    });
    
    const data = await response.json();
    
    if (data.correct) {
      if (challengeTimer) clearInterval(challengeTimer);
      
      showToast(`🎉 Correct! +${data.score} points`);
      
      // Update progress
      userProgress.solved++;
      userProgress.score += data.score;
      userProgress.streak++;
      saveProgress();
      loadStats();
      
    } else {
      showToast('Not quite right. Try again!', true);
      document.getElementById('challenge-user-output').textContent = data.user_output || '';
    }
    
  } catch (error) {
    showToast('Verification failed', true);
  }
}

function loadStats() {
  document.getElementById('stat-solved').textContent = userProgress.solved;
  document.getElementById('stat-streak').textContent = userProgress.streak;
  document.getElementById('stat-score').textContent = userProgress.score;
}

// ==================== AI GENERATOR ====================
async function generateFromDescription() {
  const description = document.getElementById('ai-description').value;
  
  if (!description.trim()) {
    showToast('Enter a description first', true);
    return;
  }
  
  const resultDiv = document.getElementById('ai-result');
  resultDiv.style.display = 'block';
  document.getElementById('ai-preview-output').textContent = 'Generating...';
  document.getElementById('ai-generated-code').textContent = '';
  
  try {
    const response = await fetch('/api/natural-language', {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ description })
    });
    
    const data = await response.json();
    
    if (data.error) {
      showToast(data.error, true);
      resultDiv.style.display = 'none';
      return;
    }
    
    document.getElementById('ai-pattern-name').textContent = data.pattern_name || 'Generated Pattern';
    document.getElementById('ai-confidence').textContent = `${data.confidence || 'High'} Confidence`;
    document.getElementById('ai-preview-output').textContent = data.pattern;
    document.getElementById('ai-generated-code').textContent = data.code;
    
    window.aiGeneratedPattern = data.pattern;
    window.aiGeneratedCode = data.code;
    
  } catch (error) {
    showToast('Generation failed', true);
    resultDiv.style.display = 'none';
  }
}

function useSuggestion(text) {
  document.getElementById('ai-description').value = text;
  generateFromDescription();
}

function useInEditor() {
  if (window.aiGeneratedPattern) {
    document.getElementById('pattern').value = window.aiGeneratedPattern;
    switchTab('editor');
    livePreview();
  }
}

function copyAICode() {
  if (window.aiGeneratedCode) {
    navigator.clipboard.writeText(window.aiGeneratedCode);
    showToast('Code copied!');
  }
}

// ==================== HISTORY ====================
function saveToHistory(pattern, name, language) {
  let history = JSON.parse(localStorage.getItem('patternHistory') || '[]');
  
  history.unshift({
    pattern,
    name,
    language,
    timestamp: Date.now()
  });
  
  // Keep last 20 items
  history = history.slice(0, 20);
  localStorage.setItem('patternHistory', JSON.stringify(history));
}

function showHistory() {
  const modal = document.getElementById('history-modal');
  const list = document.getElementById('history-list');
  
  const history = JSON.parse(localStorage.getItem('patternHistory') || '[]');
  
  if (history.length === 0) {
    list.innerHTML = '<p class="empty-state">No patterns in history yet</p>';
  } else {
    list.innerHTML = history.map((item, i) => `
      <div class="history-item" onclick="useHistoryItem(${i})">
        <pre>${escapeHtml(item.pattern.substring(0, 100))}</pre>
        <div class="meta">
          <div>${item.name || 'Pattern'}</div>
          <div>${new Date(item.timestamp).toLocaleDateString()}</div>
        </div>
      </div>
    `).join('');
  }
  
  modal.classList.add('active');
}

function useHistoryItem(index) {
  const history = JSON.parse(localStorage.getItem('patternHistory') || '[]');
  if (history[index]) {
    document.getElementById('pattern').value = history[index].pattern;
    document.getElementById('language').value = history[index].language || 'python';
    updateLangBadge(history[index].language || 'python');
    switchTab('editor');
    livePreview();
    closeModal('history-modal');
  }
}

// ==================== PROGRESS ====================
function loadProgress() {
  return JSON.parse(localStorage.getItem('userProgress') || '{"solved":0,"streak":0,"score":0,"achievements":[]}');
}

function saveProgress() {
  localStorage.setItem('userProgress', JSON.stringify(userProgress));
}

function updateProgress(action) {
  if (action === 'pattern_generated') {
    // Could track patterns generated
  }
  saveProgress();
}

function showProgress() {
  const modal = document.getElementById('progress-modal');
  
  document.getElementById('progress-completed').textContent = userProgress.solved;
  document.getElementById('progress-streak').textContent = userProgress.streak;
  document.getElementById('progress-score').textContent = userProgress.score;
  
  // Render achievements
  const achievements = [
    { id: 'first', icon: 'fas fa-star', name: 'First Steps', unlocked: userProgress.solved >= 1 },
    { id: 'five', icon: 'fas fa-medal', name: '5 Patterns', unlocked: userProgress.solved >= 5 },
    { id: 'ten', icon: 'fas fa-trophy', name: '10 Patterns', unlocked: userProgress.solved >= 10 },
    { id: 'streak3', icon: 'fas fa-fire', name: '3 Day Streak', unlocked: userProgress.streak >= 3 },
    { id: 'score100', icon: 'fas fa-gem', name: '100 Points', unlocked: userProgress.score >= 100 }
  ];
  
  document.getElementById('achievements-grid').innerHTML = achievements.map(a => `
    <div class="achievement ${a.unlocked ? 'unlocked' : ''}">
      <i class="${a.icon}"></i>
      <span>${a.name}</span>
    </div>
  `).join('');
  
  modal.classList.add('active');
}

// ==================== EXAMPLES ====================
async function showExamples() {
  const modal = document.getElementById('examples-modal');
  const grid = document.getElementById('examples-grid');
  
  if (Object.keys(patternExamples).length === 0) {
    try {
      const response = await fetch('/api/examples');
      patternExamples = await response.json();
    } catch (error) {
      patternExamples = getDefaultExamples();
    }
  }
  
  grid.innerHTML = Object.entries(patternExamples).map(([type, pattern]) => `
    <div class="example-card" onclick="useExample('${type}')">
      <h4>${formatPatternName(type)}</h4>
      <pre>${escapeHtml(pattern)}</pre>
    </div>
  `).join('');
  
  modal.classList.add('active');
}

function useExample(type) {
  const pattern = patternExamples[type];
  if (pattern) {
    document.getElementById('pattern').value = pattern;
    livePreview();
    closeModal('examples-modal');
  }
}

function getDefaultExamples() {
  return {
    'INCREASING': '*\n**\n***\n****\n*****',
    'DECREASING': '*****\n****\n***\n**\n*',
    'PYRAMID': '    *\n   ***\n  *****\n *******\n*********',
    'DIAMOND': '  *\n ***\n*****\n ***\n  *',
    'NUMBER_INC': '1\n12\n123\n1234\n12345'
  };
}

// ==================== UTILITIES ====================
function closeModal(modalId) {
  document.getElementById(modalId).classList.remove('active');
}

function showDetailedInfo(data) {
  const badgesEl = document.getElementById('badges');
  const difficultyClass = (data.difficulty || 'easy').toLowerCase();
  badgesEl.innerHTML = `<span class="badge badge-${difficultyClass}">${data.difficulty || 'Easy'}</span>`;
  
  if (data.complexity) {
    document.getElementById('time-complexity').textContent = data.complexity.time;
    document.getElementById('space-complexity').textContent = data.complexity.space;
    document.getElementById('details-grid').style.display = 'grid';
  }
  
  if (data.detailed && data.detailed.steps && data.detailed.steps.length > 0) {
    document.getElementById('steps-list').innerHTML = data.detailed.steps.map(step => `<li>${step}</li>`).join('');
    document.getElementById('steps-container').style.display = 'block';
  }
  
  if (data.detailed && data.detailed.key_insight) {
    document.getElementById('key-insight').textContent = data.detailed.key_insight;
    document.getElementById('insight-box').style.display = 'flex';
  }
  
  if (data.concepts && data.concepts.length > 0) {
    document.getElementById('concept-tags').innerHTML = data.concepts.map(c => `<span class="concept-tag">${c}</span>`).join('');
    document.getElementById('concepts-container').style.display = 'block';
  }
}

function formatCode(code) {
  return `<code>${escapeHtml(code)}</code>`;
}

function escapeHtml(text) {
  const div = document.createElement('div');
  div.textContent = text;
  return div.innerHTML;
}

function formatPatternName(type) {
  return type.split('_').map(w => w.charAt(0).toUpperCase() + w.slice(1).toLowerCase()).join(' ');
}

function updateLangBadge(lang) {
  document.getElementById('lang-badge').textContent = LANG_NAMES[lang] || lang;
}

async function copyCode() {
  const outputEl = document.getElementById('output');
  const code = outputEl.textContent;
  
  if (!code || code.includes('Generating')) return;
  
  try {
    await navigator.clipboard.writeText(code);
    showToast('Code copied!');
  } catch (err) {
    showToast('Failed to copy', true);
  }
}

function clearPattern() {
  document.getElementById('pattern').value = '';
  document.getElementById('live-preview').textContent = 'Your pattern preview will appear here';
  document.getElementById('preview-status').textContent = 'Waiting for input...';
  currentPattern = '';
}

function showToast(message, isError = false) {
  const toast = document.getElementById('toast');
  const toastMessage = document.getElementById('toast-message');
  const toastIcon = document.getElementById('toast-icon');
  
  toastMessage.textContent = message;
  toastIcon.className = isError ? 'fas fa-exclamation-circle' : 'fas fa-check-circle';
  toast.className = isError ? 'toast error show' : 'toast show';
  
  setTimeout(() => toast.classList.remove('show'), 3000);
}

// ==================== INITIALIZATION ====================
document.addEventListener('DOMContentLoaded', () => {
  loadTheme();
  updateLangBadge(document.getElementById('language').value);
  loadStats();
  
  // Language change handler
  document.getElementById('language').addEventListener('change', (e) => {
    updateLangBadge(e.target.value);
  });
  
  // Modal backdrop clicks
  document.querySelectorAll('.modal').forEach(modal => {
    modal.addEventListener('click', (e) => {
      if (e.target === modal) {
        modal.classList.remove('active');
      }
    });
  });
  
  // Keyboard shortcuts
  document.addEventListener('keydown', (e) => {
    if ((e.ctrlKey || e.metaKey) && e.key === 'Enter') {
      generate();
    }
    if (e.key === 'Escape') {
      document.querySelectorAll('.modal.active').forEach(m => m.classList.remove('active'));
    }
  });
  
  // Check for share link
  const params = new URLSearchParams(window.location.search);
  const shareData = params.get('share');
  if (shareData) {
    try {
      const data = JSON.parse(atob(shareData));
      document.getElementById('pattern').value = data.pattern;
      document.getElementById('language').value = data.language;
      updateLangBadge(data.language);
      livePreview();
      history.replaceState({}, '', window.location.pathname);
    } catch (e) {
      console.error('Invalid share link');
    }
  }
});

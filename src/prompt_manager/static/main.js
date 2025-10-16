// Minimal, readable JS that does everything client-side.

function $(sel) { return document.querySelector(sel); }
function $all(sel) { return Array.from(document.querySelectorAll(sel)); }

const selectAllCheckbox = $('#selectAll');
const optionsList = $all('input[name="choice"]');
const copyBtn = $('#copyBtn');
const copyLabelsBtn = $('#copyLabelsBtn');
const preview = $('#preview');
const formatSelect = $('#formatSelect');
const msg = $('#msg');

function getChecked() {
  return $all('input[name="choice"]:checked');
}

function buildText(checkedInputs, mode='value', format='newline') {
  const items = checkedInputs.map(input => {
    if (mode === 'label') {
      // label is the text after the checkbox in DOM
      return input.parentElement.querySelector('.label').innerText.trim();
    }
    return input.value;
  });

  if (format === 'comma') return items.join(', ');
  if (format === 'space') return items.join(' ');
  return items.join('\n');
}

function updatePreview() {
  const checked = getChecked();
  const text = buildText(checked, 'value', formatSelect.value);
  preview.value = text;
}

function showMsg(text, timeout = 2000) {
  msg.textContent = text;
  if (timeout > 0) {
    setTimeout(() => { if (msg.textContent === text) msg.textContent = ''; }, timeout);
  }
}

// select all toggle
selectAllCheckbox?.addEventListener('change', (e) => {
  const checked = e.target.checked;
  optionsList.forEach(input => input.checked = checked);
  updatePreview();
});

// individual checkbox changes
$options = $all('input[name="choice"]');
$options.forEach(inp => {
  inp.addEventListener('change', () => {
    // keep selectAll in sync
    const all = $all('input[name="choice"]');
    const checked = getChecked();
    if (checked.length === all.length) selectAllCheckbox.checked = true;
    else selectAllCheckbox.checked = false;
    updatePreview();
  });
});

formatSelect.addEventListener('change', updatePreview);

// Copy function with clipboard API + fallback
async function copyText(text) {
  if (!text) {
    showMsg('Nothing selected to copy', 2000);
    return false;
  }
  try {
    await navigator.clipboard.writeText(text);
    showMsg('Copied to clipboard ✔', 1500);
    return true;
  } catch (err) {
    // fallback: select textarea and execCommand
    try {
      preview.select();
      document.execCommand('copy');
      showMsg('Copied (fallback) ✔', 1500);
      return true;
    } catch (err2) {
      showMsg('Copy failed — your browser may block clipboard access', 3000);
      return false;
    }
  }
}

copyBtn.addEventListener('click', async () => {
  const checked = getChecked();
  const text = buildText(checked, 'value', formatSelect.value);
  await copyText(text);
});

copyLabelsBtn.addEventListener('click', async () => {
  const checked = getChecked();
  const text = buildText(checked, 'label', formatSelect.value);
  await copyText(text);
});
// Add this to your existing main.js file

// Function to create a new prompt
async function createPrompt(promptData) {
  try {
    const response = await fetch('/prompts', {
      method: 'POST',
      headers: {
        'Content-Type': 'application/json',
      },
      body: JSON.stringify(promptData)
    });

    if (!response.ok) {
      throw new Error(`HTTP error! status: ${response.status}`);
    }

    const result = await response.json();
    return result;
  } catch (error) {
    console.error('Error creating prompt:', error);
    throw error;
  }
}

// Update this function in main.js
async function refreshPromptsList() {
  try {
    const response = await fetch('/prompts');
    const result = await response.json();
    
    // Clear existing options
    const optionsList = document.getElementById('optionsList');
    optionsList.innerHTML = '';
    
    // Add new options
    result.data.forEach(prompt => {
      const listItem = document.createElement('li');
      listItem.innerHTML = `
        <label>
          <input type="checkbox" name="choice" value="${prompt.content}" data-id="prompt_${prompt.prompt_id}">
          <span class="label">${prompt.title}</span>
        </label>
      `;
      optionsList.appendChild(listItem);
    });
    
    // RE-ATTACH EVENT LISTENERS TO NEW CHECKBOXES
    attachCheckboxListeners();
    
  } catch (error) {
    console.error('Error refreshing prompts:', error);
  }
}

// Create a function to attach listeners
function attachCheckboxListeners() {
  const $options = $all('input[name="choice"]');
  $options.forEach(inp => {
    inp.removeEventListener('change', handleCheckboxChange); // Remove old listeners
    inp.addEventListener('change', handleCheckboxChange);
  });
}

// Extract the checkbox change handler
function handleCheckboxChange() {
  const all = $all('input[name="choice"]');
  const checked = getChecked();
  if (checked.length === all.length) selectAllCheckbox.checked = true;
  else selectAllCheckbox.checked = false;
  updatePreview();
}

// Function to show messages
function showMessage(message, type = 'success') {
  const messageDiv = document.getElementById('createMessage');
  messageDiv.textContent = message;
  messageDiv.className = `message ${type}`;
  
  // Clear message after 5 seconds
  setTimeout(() => {
    messageDiv.textContent = '';
    messageDiv.className = 'message';
  }, 5000);
}

// Add event listener when DOM is loaded
document.addEventListener('DOMContentLoaded', function() {
  const createForm = document.getElementById('createPromptForm');
  
  if (createForm) {
    createForm.addEventListener('submit', async function(e) {
      e.preventDefault(); // Prevent normal form submission
      
      // Get form data
      const formData = new FormData(createForm);
      const promptData = {
        title: formData.get('title').trim(),
        content: formData.get('content').trim(),
        tags: formData.get('tags').trim() || null
      };
      
      // Validate required fields
      if (!promptData.title || !promptData.content) {
        showMessage('Title and content are required!', 'error');
        return;
      }
      
      try {
        // Disable submit button during request
        const submitBtn = document.getElementById('createPromptBtn');
        submitBtn.disabled = true;
        submitBtn.textContent = 'Adding...';
        
        // Create the prompt
        const result = await createPrompt(promptData);
        
        // Show success message
        showMessage(result.message, 'success');
        
        // Clear the form
        createForm.reset();
        
        // Refresh the prompts list
        await refreshPromptsList();
        
      } catch (error) {
        showMessage('Error creating prompt. Please try again.', 'error');
      } finally {
        // Re-enable submit button
        const submitBtn = document.getElementById('createPromptBtn');
        submitBtn.disabled = false;
        submitBtn.textContent = 'Add Prompt';
      }
    });
  }
});
// init preview on load
updatePreview();

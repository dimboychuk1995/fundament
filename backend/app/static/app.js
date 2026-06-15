const form = document.getElementById('tenantForm');
const loginForm = document.getElementById('loginForm');
const result = document.getElementById('result');
const submitBtn = document.getElementById('submitBtn');
const loginBtn = document.getElementById('loginBtn');
const apiStatus = document.getElementById('apiStatus');

function setResult(message, mode) {
  result.classList.remove('ok', 'err');
  if (mode) {
    result.classList.add(mode);
  }
  result.textContent = message;
}

async function checkApiHealth() {
  try {
    const resp = await fetch('/health', { method: 'GET' });
    apiStatus.textContent = resp.ok ? 'Online' : 'Unavailable';
  } catch (error) {
    apiStatus.textContent = 'Unavailable';
  }
}

form.addEventListener('submit', async (event) => {
  event.preventDefault();

  const payload = {
    company: form.company.value.trim(),
    full_name: form.full_name.value.trim(),
    phone: form.phone.value.trim(),
    email: form.email.value.trim(),
    password: form.password.value,
    address: form.address.value.trim(),
  };

  submitBtn.disabled = true;
  setResult('Creating tenant...', null);

  try {
    const resp = await fetch('/api/v1/tenants/register', {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify(payload),
    });

    const data = await resp.json();

    if (!resp.ok) {
      const detail = data?.detail || 'Failed to create tenant';
      setResult(`Error: ${detail}`, 'err');
      return;
    }

    setResult(
      [
        'Tenant created successfully',
        `tenant_id: ${data.tenant_id}`,
        `tenant_slug: ${data.tenant_slug}`,
        `tenant_db_name: ${data.tenant_db_name}`,
        `owner_user_id: ${data.owner_user_id}`,
      ].join('\n'),
      'ok'
    );

    form.reset();
  } catch (error) {
    setResult(`Network error: ${error.message}`, 'err');
  } finally {
    submitBtn.disabled = false;
  }
});

loginForm.addEventListener('submit', async (event) => {
  event.preventDefault();

  const payload = {
    email: loginForm.login_email.value.trim(),
    password: loginForm.login_password.value,
  };

  loginBtn.disabled = true;
  setResult('Logging in...', null);

  try {
    const resp = await fetch('/api/v1/auth/login', {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify(payload),
    });

    const data = await resp.json();

    if (!resp.ok) {
      const detail = data?.detail || 'Login failed';
      setResult(`Error: ${detail}`, 'err');
      return;
    }

    setResult(
      [
        'Login successful',
        `user_id: ${data.user_id}`,
        `tenant_id: ${data.tenant_id}`,
        `tenant_slug: ${data.tenant_slug}`,
        `token_type: ${data.token_type}`,
        `access_token: ${data.access_token}`,
      ].join('\n'),
      'ok'
    );
  } catch (error) {
    setResult(`Network error: ${error.message}`, 'err');
  } finally {
    loginBtn.disabled = false;
  }
});

checkApiHealth();

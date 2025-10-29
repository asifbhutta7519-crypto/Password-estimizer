document.getElementById('pw-form').addEventListener('submit', async function(e){
  e.preventDefault();
  const pw = document.getElementById('password').value;
  const resDiv = document.getElementById('result');
  const jsonPre = document.getElementById('result-json');
  const readable = document.getElementById('result-readable');
  const note = document.getElementById('result-note');

  try {
    const resp = await fetch('/api/calculate', {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ password: pw })
    });
    const data = await resp.json();
    jsonPre.textContent = JSON.stringify(data, null, 2);
    readable.textContent = 'Human readable: ' + (data.readable || '');
    note.textContent = data.note || '';
    resDiv.style.display = 'block';
  } catch (err) {
    jsonPre.textContent = 'Error: ' + err;
    resDiv.style.display = 'block';
  }
});
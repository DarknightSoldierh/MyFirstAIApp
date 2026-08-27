import os

files = {}

files['static/styles.css'] = '''* { box-sizing: border-box; }

body {
    margin: 0;
    min-height: 100vh;
    display: flex;
    justify-content: center;
    align-items: center;
    font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif;
    color: #f0f0f5;
    background: linear-gradient(135deg, #0a0a0f 0%, #1a1025 50%, #0f0a1a 100%);
    background-size: 200% 200%;
    animation: gradientShift 15s ease infinite;
    padding: 2rem;
}

@keyframes gradientShift {
    0% { background-position: 0% 50%; }
    50% { background-position: 100% 50%; }
    100% { background-position: 0% 50%; }
}

.glass-card {
    background: rgba(32, 32, 40, 0.55);
    backdrop-filter: blur(20px) saturate(180%);
    -webkit-backdrop-filter: blur(20px) saturate(180%);
    border: 1px solid rgba(255, 255, 255, 0.08);
    border-radius: 20px;
    padding: 2.5rem;
    box-shadow: 0 8px 32px rgba(0, 0, 0, 0.5), 0 0 40px rgba(130, 87, 229, 0.15), inset 0 1px 0 rgba(255, 255, 255, 0.06);
    width: 100%;
    max-width: 400px;
}

.glass-card.wide { max-width: 640px; }

h1, h2 {
    margin-top: 0;
    background: linear-gradient(135deg, #b794ff, #8257e5);
    -webkit-background-clip: text;
    background-clip: text;
    color: transparent;
    text-align: center;
}

.input-group { margin-bottom: 1.25rem; text-align: left; }
label { display: block; margin-bottom: 0.5rem; font-size: 0.85rem; color: #b0b0c0; }

input, textarea {
    width: 100%;
    padding: 0.85rem 1rem;
    background: rgba(10, 10, 15, 0.6);
    border: 1px solid rgba(255, 255, 255, 0.1);
    border-radius: 10px;
    color: #fff;
    font-size: 1rem;
    transition: all 0.2s ease;
}

input:focus, textarea:focus {
    outline: none;
    border-color: #8257e5;
    box-shadow: 0 0 0 3px rgba(130, 87, 229, 0.25), 0 0 20px rgba(130, 87, 229, 0.3);
}

textarea { min-height: 100px; resize: vertical; font-family: inherit; }

button {
    width: 100%;
    padding: 0.9rem;
    background: linear-gradient(135deg, #8257e5, #6d3fd6);
    color: #fff;
    border: none;
    border-radius: 10px;
    font-size: 1rem;
    font-weight: 600;
    cursor: pointer;
    margin-top: 0.5rem;
    box-shadow: 0 4px 16px rgba(130, 87, 229, 0.4);
    transition: all 0.2s ease;
}

button:hover { transform: translateY(-2px); box-shadow: 0 6px 24px rgba(130, 87, 229, 0.6); }
button:active { transform: translateY(0); }

.error {
    color: #ff6b7d;
    background: rgba(255, 107, 125, 0.1);
    border: 1px solid rgba(255, 107, 125, 0.3);
    border-radius: 8px;
    padding: 0.75rem;
    font-size: 0.875rem;
    margin-top: 1rem;
    text-align: center;
}

.hint { color: #8a8a9a; font-size: 0.75rem; margin: -0.5rem 0 1rem 0; line-height: 1.4; }
.link-row { text-align: center; margin-top: 1.5rem; }
a { color: #b794ff; text-decoration: none; font-size: 0.9rem; transition: color 0.2s; }
a:hover { color: #d4bfff; }

.entry-list { list-style: none; padding: 0; margin: 1.5rem 0 0 0; }

.entry-item {
    background: rgba(10, 10, 15, 0.5);
    border: 1px solid rgba(255, 255, 255, 0.06);
    border-radius: 12px;
    padding: 1.25rem;
    margin-bottom: 1rem;
    box-shadow: 0 4px 12px rgba(0, 0, 0, 0.3);
    transition: transform 0.2s ease;
}

.entry-item:hover { transform: translateY(-2px); }
.entry-content { margin: 0 0 0.5rem 0; line-height: 1.5; }
.entry-time { margin: 0; font-size: 0.75rem; color: #7a7a8a; }

.top-bar { display: flex; justify-content: space-between; align-items: center; margin-bottom: 1.5rem; }
.emoji-lock { font-size: 2rem; display: block; text-align: center; margin-bottom: 0.5rem; }
'''

files['templates/login.html'] = '''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>Private Journal - Login</title>
<link rel="stylesheet" href="{{ url_for('static', filename='styles.css') }}">
</head>
<body>
<div class="glass-card">
<span class="emoji-lock">\U0001F512</span>
<h2>Private Journal</h2>
<form action="{{ url_for('auth.login') }}" method="POST">
<div class="input-group">
<label for="username">Username</label>
<input type="text" id="username" name="username" required autocomplete="off">
</div>
<div class="input-group">
<label for="password">Password</label>
<input type="password" id="password" name="password" required>
</div>
<button type="submit">Unlock Vault</button>
</form>
{% if error %}<p class="error">{{ error }}</p>{% endif %}
<div class="link-row">
<a href="{{ url_for('auth.register') }}">Need an account? Register</a>
</div>
</div>
</body>
</html>
'''

files['templates/register.html'] = '''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>Register - Private Journal</title>
<link rel="stylesheet" href="{{ url_for('static', filename='styles.css') }}">
</head>
<body>
<div class="glass-card">
<h2>Create Account</h2>
<form action="{{ url_for('auth.register') }}" method="POST">
<div class="input-group">
<label for="username">Username</label>
<input type="text" id="username" name="username" required autocomplete="off">
</div>
<div class="input-group">
<label for="email">Email</label>
<input type="email" id="email" name="email" required>
</div>
<div class="input-group">
<label for="password">Password</label>
<input type="password" id="password" name="password" required>
<p class="hint">Min 6 characters, 1 uppercase letter, 1 number, 1 symbol</p>
</div>
<button type="submit">Register</button>
</form>
{% if error %}<p class="error">{{ error }}</p>{% endif %}
<div class="link-row">
<a href="{{ url_for('auth.login') }}">Already have an account? Login</a>
</div>
</div>
</body>
</html>
'''

files['templates/index.html'] = '''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>Journal</title>
<link rel="stylesheet" href="{{ url_for('static', filename='styles.css') }}">
</head>
<body>
<div class="glass-card wide">
<div class="top-bar">
<h1 style="margin:0;">Your Journal</h1>
<a href="{{ url_for('auth.logout') }}">Logout</a>
</div>
<form action="{{ url_for('routes.add_entry') }}" method="post">
<textarea name="entry" placeholder="Write something..." required></textarea>
<button type="submit">Add Entry</button>
</form>
<ul class="entry-list">
{% for entry in entries %}
<li class="entry-item">
<p class="entry-content">{{ entry.content }}</p>
<p class="entry-time">{{ entry.created_at }}</p>
</li>
{% endfor %}
</ul>
</div>
</body>
</html>
'''

files['templates/check_email.html'] = '''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<title>Check your email</title>
<link rel="stylesheet" href="{{ url_for('static', filename='styles.css') }}">
</head>
<body>
<div class="glass-card" style="text-align:center;">
<span class="emoji-lock">\U0001F4E7</span>
<h2>Check your email</h2>
<p>We sent a confirmation link to<br><strong>{{ email }}</strong></p>
<p style="color:#8a8a9a; font-size:0.9rem;">Click the link to activate your account, then log in.</p>
</div>
</body>
</html>
'''

for path, content in files.items():
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, 'w') as f:
        f.write(content)
    print(f"Wrote {path} ({len(content)} bytes)")

print("Done. All files overwritten cleanly.")

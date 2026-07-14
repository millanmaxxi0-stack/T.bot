# HTML Templates for avatar picker, captcha, and limit screens

AVATAR_PICKER_HTML = """
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0, user-scalable=no">
    <title>AI Avatar Studio</title>
    <style>
        * { margin: 0; padding: 0; box-sizing: border-box; }
        
        @import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;600;700;800&display=swap');
        
        body {
            font-family: 'Inter', -apple-system, BlinkMacSystemFont, sans-serif;
            background: linear-gradient(135deg, #0f0c29, #302b63, #24243e);
            min-height: 100vh;
            display: flex;
            flex-direction: column;
            align-items: center;
            padding: 20px;
            color: #fff;
            overflow-x: hidden;
        }
        
        /* Animated background particles */
        .particles {
            position: fixed;
            top: 0;
            left: 0;
            width: 100%;
            height: 100%;
            pointer-events: none;
            z-index: 0;
            overflow: hidden;
        }
        
        .particle {
            position: absolute;
            width: 6px;
            height: 6px;
            background: rgba(255, 255, 255, 0.1);
            border-radius: 50%;
            animation: float 15s infinite;
        }
        
        @keyframes float {
            0%, 100% { transform: translateY(0) rotate(0deg); opacity: 0.3; }
            50% { transform: translateY(-100vh) rotate(180deg); opacity: 0.8; }
        }
        
        .container {
            max-width: 500px;
            width: 100%;
            z-index: 1;
            position: relative;
        }
        
        /* Header with glow */
        .header {
            text-align: center;
            margin-bottom: 30px;
            animation: fadeInDown 0.8s ease;
        }
        
        @keyframes fadeInDown {
            from { opacity: 0; transform: translateY(-30px); }
            to { opacity: 1; transform: translateY(0); }
        }
        
        .header-icon {
            font-size: 64px;
            margin-bottom: 10px;
            animation: pulse 2s infinite;
        }
        
        @keyframes pulse {
            0%, 100% { transform: scale(1); }
            50% { transform: scale(1.1); }
        }
        
        .header h1 {
            font-size: 28px;
            font-weight: 800;
            background: linear-gradient(135deg, #667eea, #764ba2, #f093fb);
            -webkit-background-clip: text;
            -webkit-text-fill-color: transparent;
            background-clip: text;
            text-shadow: none;
        }
        
        .header p {
            color: rgba(255,255,255,0.6);
            font-size: 14px;
            margin-top: 8px;
        }
        
        .diamonds-badge {
            display: inline-flex;
            align-items: center;
            gap: 6px;
            background: rgba(255, 215, 0, 0.15);
            border: 1px solid rgba(255, 215, 0, 0.3);
            padding: 8px 16px;
            border-radius: 50px;
            font-size: 14px;
            font-weight: 600;
            color: #ffd700;
            margin-top: 12px;
            animation: fadeInUp 0.6s ease;
        }
        
        @keyframes fadeInUp {
            from { opacity: 0; transform: translateY(20px); }
            to { opacity: 1; transform: translateY(0); }
        }
        
        .daily-counter {
            display: flex;
            justify-content: center;
            gap: 6px;
            margin-top: 10px;
        }
        
        .daily-dot {
            width: 12px;
            height: 12px;
            border-radius: 50%;
            background: rgba(255,255,255,0.1);
            border: 1px solid rgba(255,255,255,0.2);
            transition: all 0.3s ease;
        }
        
        .daily-dot.used {
            background: linear-gradient(135deg, #667eea, #764ba2);
            border-color: #764ba2;
            box-shadow: 0 0 10px rgba(118, 75, 162, 0.5);
        }
        
        .daily-dot.active {
            background: linear-gradient(135deg, #f093fb, #f5576c);
            border-color: #f5576c;
            box-shadow: 0 0 10px rgba(245, 87, 108, 0.5);
            animation: pulse 1.5s infinite;
        }
        
        /* Style Grid */
        .style-grid {
            display: grid;
            grid-template-columns: repeat(3, 1fr);
            gap: 12px;
            margin: 20px 0;
            animation: fadeInUp 0.8s ease;
        }
        
        .style-card {
            background: rgba(255, 255, 255, 0.05);
            border: 1px solid rgba(255, 255, 255, 0.1);
            border-radius: 16px;
            padding: 20px 12px;
            text-align: center;
            cursor: pointer;
            transition: all 0.4s cubic-bezier(0.175, 0.885, 0.32, 1.275);
            position: relative;
            overflow: hidden;
        }
        
        .style-card::before {
            content: '';
            position: absolute;
            top: 0;
            left: 0;
            right: 0;
            bottom: 0;
            background: linear-gradient(135deg, rgba(102, 126, 234, 0.1), rgba(118, 75, 162, 0.1));
            opacity: 0;
            transition: opacity 0.3s ease;
        }
        
        .style-card:hover {
            transform: translateY(-5px) scale(1.02);
            border-color: rgba(102, 126, 234, 0.5);
            box-shadow: 0 10px 40px rgba(102, 126, 234, 0.2);
        }
        
        .style-card:hover::before {
            opacity: 1;
        }
        
        .style-card.selected {
            border-color: #667eea;
            background: rgba(102, 126, 234, 0.15);
            box-shadow: 0 0 30px rgba(102, 126, 234, 0.3), inset 0 0 30px rgba(102, 126, 234, 0.05);
            transform: translateY(-5px) scale(1.05);
        }
        
        .style-card.selected::after {
            content: '✓';
            position: absolute;
            top: 8px;
            right: 8px;
            width: 24px;
            height: 24px;
            background: #667eea;
            border-radius: 50%;
            display: flex;
            align-items: center;
            justify-content: center;
            font-size: 12px;
            font-weight: bold;
            animation: scaleIn 0.3s ease;
        }
        
        @keyframes scaleIn {
            from { transform: scale(0); }
            to { transform: scale(1); }
        }
        
        .style-icon {
            font-size: 36px;
            margin-bottom: 8px;
            display: block;
        }
        
        .style-name {
            font-size: 11px;
            font-weight: 600;
            color: rgba(255,255,255,0.8);
            text-transform: uppercase;
            letter-spacing: 0.5px;
        }
        
        /* Action Buttons */
        .action-btn {
            width: 100%;
            padding: 16px;
            border: none;
            border-radius: 16px;
            font-size: 16px;
            font-weight: 700;
            cursor: pointer;
            transition: all 0.4s cubic-bezier(0.175, 0.885, 0.32, 1.275);
            margin-top: 12px;
            position: relative;
            overflow: hidden;
        }
        
        .action-btn.primary {
            background: linear-gradient(135deg, #667eea, #764ba2);
            color: white;
            box-shadow: 0 4px 20px rgba(102, 126, 234, 0.4);
        }
        
        .action-btn.primary:hover {
            transform: translateY(-3px);
            box-shadow: 0 8px 30px rgba(102, 126, 234, 0.6);
        }
        
        .action-btn.primary:active {
            transform: translateY(0);
        }
        
        .action-btn.secondary {
            background: rgba(255, 255, 255, 0.1);
            color: white;
            border: 1px solid rgba(255, 255, 255, 0.2);
        }
        
        .action-btn.secondary:hover {
            background: rgba(255, 255, 255, 0.15);
            transform: translateY(-2px);
        }
        
        /* Loading Animation */
        .loading-overlay {
            display: none;
            position: fixed;
            top: 0;
            left: 0;
            width: 100%;
            height: 100%;
            background: rgba(15, 12, 41, 0.95);
            z-index: 100;
            justify-content: center;
            align-items: center;
            flex-direction: column;
            gap: 20px;
        }
        
        .loading-overlay.active {
            display: flex;
        }
        
        .loader {
            width: 80px;
            height: 80px;
            border-radius: 50%;
            border: 4px solid rgba(102, 126, 234, 0.1);
            border-top: 4px solid #667eea;
            animation: spin 1s linear infinite;
        }
        
        .loader-ring {
            position: absolute;
            width: 100px;
            height: 100px;
            border-radius: 50%;
            border: 4px solid transparent;
            border-top: 4px solid #764ba2;
            animation: spin 1.5s linear infinite reverse;
        }
        
        @keyframes spin {
            to { transform: rotate(360deg); }
        }
        
        .loading-text {
            color: rgba(255,255,255,0.8);
            font-size: 16px;
            font-weight: 600;
            animation: pulse 1.5s infinite;
        }
        
        .loading-progress {
            width: 200px;
            height: 4px;
            background: rgba(255,255,255,0.1);
            border-radius: 2px;
            overflow: hidden;
        }
        
        .loading-progress-bar {
            height: 100%;
            width: 0%;
            background: linear-gradient(90deg, #667eea, #764ba2, #f093fb);
            border-radius: 2px;
            animation: progress 8s ease-in-out infinite;
        }
        
        @keyframes progress {
            0% { width: 0%; }
            50% { width: 70%; }
            100% { width: 95%; }
        }
        
        /* Categories */
        .category-tabs {
            display: flex;
            gap: 8px;
            margin: 15px 0;
            overflow-x: auto;
            padding-bottom: 5px;
            scrollbar-width: none;
        }
        
        .category-tabs::-webkit-scrollbar {
            display: none;
        }
        
        .category-tab {
            padding: 8px 16px;
            border-radius: 50px;
            border: 1px solid rgba(255,255,255,0.15);
            background: rgba(255,255,255,0.05);
            color: rgba(255,255,255,0.6);
            font-size: 12px;
            font-weight: 600;
            cursor: pointer;
            transition: all 0.3s ease;
            white-space: nowrap;
        }
        
        .category-tab.active {
            background: linear-gradient(135deg, rgba(102, 126, 234, 0.3), rgba(118, 75, 162, 0.3));
            border-color: #667eea;
            color: white;
        }
        
        .category-tab:hover {
            background: rgba(255,255,255,0.1);
            color: white;
        }
        
        /* Footer */
        .footer {
            text-align: center;
            margin-top: 30px;
            padding: 20px;
            color: rgba(255,255,255,0.3);
            font-size: 12px;
        }
        
        @media (max-width: 480px) {
            .style-grid {
                grid-template-columns: repeat(3, 1fr);
                gap: 8px;
            }
            .style-card {
                padding: 15px 8px;
            }
            .style-icon {
                font-size: 28px;
            }
            .header h1 {
                font-size: 22px;
            }
        }
    </style>
</head>
<body>
    <div class="particles" id="particles"></div>
    
    <div class="container">
        <div class="header">
            <div class="header-icon">🎨</div>
            <h1>AI Avatar Studio</h1>
            <p>Choose your style and create magic</p>
            <div class="diamonds-badge">
                💎 <span id="diamondCount">0</span> Diamonds
            </div>
            <div class="daily-counter" id="dailyCounter"></div>
        </div>
        
        <div class="category-tabs" id="categoryTabs">
            <div class="category-tab active" data-cat="all">✨ All</div>
            <div class="category-tab" data-cat="realistic">📸 Realistic</div>
            <div class="category-tab" data-cat="artistic">🎨 Artistic</div>
            <div class="category-tab" data-cat="anime">🎌 Anime</div>
            <div class="category-tab" data-cat="fantasy">🐉 Fantasy</div>
        </div>
        
        <div class="style-grid" id="styleGrid">
            <!-- Generated by JavaScript -->
        </div>
        
        <button class="action-btn primary" id="createBtn" onclick="createAvatar()">
            ✨ Create Avatar
        </button>
        <button class="action-btn secondary" id="backBtn" onclick="closeApp()" style="margin-top:8px">
            🔙 Back to Bot
        </button>
    </div>
    
    <div class="loading-overlay" id="loadingOverlay">
        <div style="position:relative;display:flex;justify-content:center;align-items:center">
            <div class="loader"></div>
            <div class="loader-ring"></div>
        </div>
        <div class="loading-text" id="loadingText">✨ Creating your masterpiece...</div>
        <div class="loading-progress">
            <div class="loading-progress-bar"></div>
        </div>
    </div>
    
    <script>
        const styles = [
            { id: 'realistic', icon: '📸', name: 'Realistic', cat: 'realistic' },
            { id: 'anime', icon: '🎌', name: 'Anime', cat: 'anime' },
            { id: 'oil_painting', icon: '🖼️', name: 'Oil Painting', cat: 'artistic' },
            { id: 'watercolor', icon: '💧', name: 'Watercolor', cat: 'artistic' },
            { id: 'sketch', icon: '✏️', name: 'Sketch', cat: 'artistic' },
            { id: 'pixel', icon: '📟', name: 'Pixel Art', cat: 'artistic' },
            { id: '3d_render', icon: '🎮', name: '3D Render', cat: 'realistic' },
            { id: 'cyberpunk', icon: '🤖', name: 'Cyberpunk', cat: 'fantasy' },
            { id: 'steampunk', icon: '⚙️', name: 'Steampunk', cat: 'fantasy' },
            { id: 'fantasy', icon: '🐉', name: 'Fantasy', cat: 'fantasy' },
            { id: 'cartoon', icon: '📺', name: 'Cartoon', cat: 'anime' },
            { id: 'comic', icon: '💥', name: 'Comic', cat: 'artistic' },
            { id: 'glitch', icon: '📺', name: 'Glitch', cat: 'artistic' },
            { id: 'vaporwave', icon: '🌴', name: 'Vaporwave', cat: 'fantasy' },
            { id: 'minimalist', icon: '⬜', name: 'Minimalist', cat: 'artistic' },
            { id: 'popart', icon: '🍅', name: 'Pop Art', cat: 'artistic' },
            { id: 'gothic', icon: '🦇', name: 'Gothic', cat: 'fantasy' },
            { id: 'chalk', icon: '🧵', name: 'Chalk', cat: 'artistic' },
            { id: 'pastel', icon: '🌸', name: 'Pastel', cat: 'artistic' },
            { id: 'charcoal', icon: '⚫', name: 'Charcoal', cat: 'artistic' },
            { id: 'mosaic', icon: '🟦', name: 'Mosaic', cat: 'artistic' },
            { id: 'origami', icon: '📄', name: 'Origami', cat: 'artistic' },
            { id: 'neon', icon: '💡', name: 'Neon', cat: 'fantasy' },
            { id: 'hologram', icon: '👻', name: 'Hologram', cat: 'fantasy' }
        ];
        
        let selectedStyle = null;
        let currentCategory = 'all';
        
        // Generate particles
        for (let i = 0; i < 30; i++) {
            const p = document.createElement('div');
            p.className = 'particle';
            p.style.left = Math.random() * 100 + '%';
            p.style.animationDelay = Math.random() * 15 + 's';
            p.style.animationDuration = (10 + Math.random() * 10) + 's';
            p.style.width = (2 + Math.random() * 6) + 'px';
            p.style.height = p.style.width;
            document.getElementById('particles').appendChild(p);
        }
        
        function renderStyles(category) {
            const grid = document.getElementById('styleGrid');
            grid.innerHTML = '';
            
            const filtered = category === 'all' ? styles : styles.filter(s => s.cat === category);
            
            filtered.forEach(style => {
                const card = document.createElement('div');
                card.className = 'style-card' + (selectedStyle === style.id ? ' selected' : '');
                card.innerHTML = `
                    <span class="style-icon">${style.icon}</span>
                    <div class="style-name">${style.name}</div>
                `;
                card.onclick = () => selectStyle(style.id);
                grid.appendChild(card);
            });
        }
        
        function selectStyle(id) {
            selectedStyle = id;
            document.querySelectorAll('.style-card').forEach(c => c.classList.remove('selected'));
            document.querySelector(`.style-card:nth-child(${styles.findIndex(s => s.id === id) + 1})`)?.classList.add('selected');
            
            // Animate
            document.getElementById('createBtn').style.animation = 'none';
            setTimeout(() => {
                document.getElementById('createBtn').style.animation = 'pulse 0.5s';
            }, 10);
        }
        
        // Category tabs
        document.querySelectorAll('.category-tab').forEach(tab => {
            tab.onclick = function() {
                document.querySelectorAll('.category-tab').forEach(t => t.classList.remove('active'));
                this.classList.add('active');
                currentCategory = this.dataset.cat;
                renderStyles(currentCategory);
            };
        });
        
        function createAvatar() {
            if (!selectedStyle) {
                document.getElementById('createBtn').style.transform = 'scale(0.95)';
                setTimeout(() => {
                    document.getElementById('createBtn').style.transform = '';
                }, 200);
                return;
            }
            
            document.getElementById('loadingOverlay').classList.add('active');
            const texts = [
                '✨ Creating your masterpiece...',
                '🎨 Applying AI filters...',
                '🌈 Enhancing colors...',
                '✨ Adding magic touches...',
                '✅ Almost done!'
            ];
            
            let i = 0;
            const interval = setInterval(() => {
                i = (i + 1) % texts.length;
                document.getElementById('loadingText').textContent = texts[i];
            }, 2000);
            
            // Notify Telegram
            Telegram.WebApp.sendData(JSON.stringify({
                action: 'create_avatar',
                style: selectedStyle
            }));
            
            setTimeout(() => {
                clearInterval(interval);
            }, 30000);
        }
        
        function closeApp() {
            Telegram.WebApp.close();
        }
        
        // Initialize
        renderStyles('all');
        
        // Setup daily counter
        function setupDailyCounter(used, total) {
            const counter = document.getElementById('dailyCounter');
            counter.innerHTML = '';
            for (let i = 0; i < total; i++) {
                const dot = document.createElement('div');
                dot.className = 'daily-dot' + (i < used ? ' used' : (i === used ? ' active' : ''));
                counter.appendChild(dot);
            }
        }
        
        // Listen for init data
        document.addEventListener('DOMContentLoaded', function() {
            if (window.Telegram?.WebApp) {
                Telegram.WebApp.ready();
                Telegram.WebApp.expand();
                
                // Get init data
                const initData = Telegram.WebApp.initDataUnsafe?.user;
                if (initData) {
                    // We can access user info
                }
            }
        });
    </script>
    <script src="https://telegram.org/js/telegram-web-app.js"></script>
</body>
</html>
"""


LIMIT_REACHED_HTML = """
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0, user-scalable=no">
    <title>Daily Limit</title>
    <style>
        * { margin: 0; padding: 0; box-sizing: border-box; }
        
        @import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;600;700;800&display=swap');
        
        body {
            font-family: 'Inter', -apple-system, BlinkMacSystemFont, sans-serif;
            background: linear-gradient(135deg, #0f0c29, #302b63, #24243e);
            min-height: 100vh;
            display: flex;
            align-items: center;
            justify-content: center;
            padding: 20px;
            color: #fff;
        }
        
        .container {
            max-width: 400px;
            width: 100%;
            text-align: center;
            animation: fadeInUp 0.8s ease;
        }
        
        @keyframes fadeInUp {
            from { opacity: 0; transform: translateY(30px); }
            to { opacity: 1; transform: translateY(0); }
        }
        
        .limit-icon {
            font-size: 80px;
            margin-bottom: 20px;
            animation: shake 0.5s ease-in-out infinite alternate;
        }
        
        @keyframes shake {
            from { transform: rotate(-5deg); }
            to { transform: rotate(5deg); }
        }
        
        .title {
            font-size: 24px;
            font-weight: 800;
            background: linear-gradient(135deg, #f093fb, #f5576c);
            -webkit-background-clip: text;
            -webkit-text-fill-color: transparent;
            background-clip: text;
            margin-bottom: 10px;
        }
        
        .subtitle {
            color: rgba(255,255,255,0.6);
            font-size: 14px;
            margin-bottom: 30px;
            line-height: 1.6;
        }
        
        .limit-card {
            background: rgba(255, 255, 255, 0.05);
            border: 1px solid rgba(255, 255, 255, 0.1);
            border-radius: 20px;
            padding: 30px;
            margin-bottom: 20px;
            backdrop-filter: blur(10px);
        }
        
        .limit-number {
            font-size: 48px;
            font-weight: 800;
            background: linear-gradient(135deg, #667eea, #764ba2);
            -webkit-background-clip: text;
            -webkit-text-fill-color: transparent;
            background-clip: text;
        }
        
        .limit-label {
            color: rgba(255,255,255,0.5);
            font-size: 12px;
            text-transform: uppercase;
            letter-spacing: 2px;
            margin-top: 5px;
        }
        
        .diamond-info {
            display: flex;
            justify-content: center;
            gap: 20px;
            margin: 20px 0;
        }
        
        .diamond-item {
            background: rgba(255, 215, 0, 0.1);
            border: 1px solid rgba(255, 215, 0, 0.2);
            border-radius: 12px;
            padding: 15px 20px;
            text-align: center;
            flex: 1;
        }
        
        .diamond-item .icon { font-size: 28px; }
        .diamond-item .value { 
            font-size: 20px; 
            font-weight: 700; 
            color: #ffd700;
            margin-top: 5px;
        }
        .diamond-item .label { 
            font-size: 10px; 
            color: rgba(255,255,255,0.4);
            text-transform: uppercase;
            letter-spacing: 1px;
            margin-top: 3px;
        }
        
        .link-box {
            background: rgba(255,255,255,0.05);
            border: 1px dashed rgba(255,255,255,0.2);
            border-radius: 12px;
            padding: 15px;
            margin: 15px 0;
            font-size: 12px;
            word-break: break-all;
            color: rgba(255,255,255,0.6);
            cursor: pointer;
            transition: all 0.3s ease;
        }
        
        .link-box:hover {
            background: rgba(255,255,255,0.1);
            border-color: #667eea;
        }
        
        .btn {
            display: inline-block;
            padding: 14px 28px;
            border: none;
            border-radius: 14px;
            font-size: 15px;
            font-weight: 700;
            cursor: pointer;
            transition: all 0.3s ease;
            margin: 5px;
            text-decoration: none;
        }
        
        .btn-primary {
            background: linear-gradient(135deg, #667eea, #764ba2);
            color: white;
            box-shadow: 0 4px 20px rgba(102, 126, 234, 0.4);
        }
        
        .btn-primary:hover {
            transform: translateY(-2px);
            box-shadow: 0 8px 30px rgba(102, 126, 234, 0.6);
        }
        
        .btn-secondary {
            background: rgba(255,255,255,0.1);
            color: white;
            border: 1px solid rgba(255,255,255,0.2);
        }
        
        .btn-secondary:hover {
            background: rgba(255,255,255,0.15);
        }
        
        .footer-text {
            color: rgba(255,255,255,0.3);
            font-size: 12px;
            margin-top: 20px;
            line-height: 1.8;
        }
    </style>
</head>
<body>
    <div class="container">
        <div class="limit-icon">⚠️</div>
        <div class="title">Daily Limit Reached!</div>
        <div class="subtitle">You have used all 5 avatar generations today.</div>
        
        <div class="limit-card">
            <div class="limit-number">5/5</div>
            <div class="limit-label">Avatars Used Today</div>
        </div>
        
        <div class="diamond-info">
            <div class="diamond-item">
                <div class="icon">💎</div>
                <div class="value" id="diamondCount">0</div>
                <div class="label">Your Diamonds</div>
            </div>
            <div class="diamond-item">
                <div class="icon">🎨</div>
                <div class="value">{needed}</div>
                <div class="label">Need for 1 Avatar</div>
            </div>
        </div>
        
        <h3 style="margin:20px 0 10px;font-size:16px;color:rgba(255,255,255,0.8)">📤 Share & Earn Diamonds</h3>
        <div class="link-box" id="shareLink" onclick="copyLink()">
            https://t.me/{bot_username}?start=ref_{user_id}
        </div>
        <p style="font-size:12px;color:rgba(255,215,0,0.7);margin-bottom:15px">
            💎 Each friend = 3 Diamonds &nbsp;|&nbsp; 🎨 3 Diamonds = 1 Avatar
        </p>
        
        <button class="btn btn-primary" onclick="shareLink()">📤 Share Link</button>
        <button class="btn btn-secondary" onclick="closeApp()">🔙 Back to Bot</button>
        
        <div class="footer-text">
            Or use a <b>Redeem Code</b> from the bot menu<br>
            to get <b>12 💎 Diamonds</b> instantly!
        </div>
    </div>
    
    <script>
        function copyLink() {
            const link = document.getElementById('shareLink');
            const text = link.textContent;
            
            if (navigator.clipboard) {
                navigator.clipboard.writeText(text).then(() => {
                    link.style.borderColor = '#ffd700';
                    link.style.background = 'rgba(255,215,0,0.1)';
                    setTimeout(() => {
                        link.style.borderColor = '';
                        link.style.background = '';
                    }, 2000);
                });
            }
            
            // Also try Telegram method
            if (window.Telegram?.WebApp) {
                Telegram.WebApp.sendData(JSON.stringify({
                    action: 'copy_link',
                    link: text
                }));
            }
        }
        
        function shareLink() {
            const link = document.getElementById('shareLink').textContent;
            const text = encodeURIComponent('🎨 Create amazing AI avatars with this bot! 🤖✨\\n\\n' + link);
            window.open(`https://t.me/share/url?url=${encodeURIComponent(link)}&text=${text}`, '_blank');
        }
        
        function closeApp() {
            if (window.Telegram?.WebApp) {
                Telegram.WebApp.sendData(JSON.stringify({ action: 'close' }));
                Telegram.WebApp.close();
            }
        }
        
        document.addEventListener('DOMContentLoaded', function() {
            if (window.Telegram?.WebApp) {
                Telegram.WebApp.ready();
                Telegram.WebApp.expand();
            }
        });
    </script>
    <script src="https://telegram.org/js/telegram-web-app.js"></script>
</body>
</html>
"""
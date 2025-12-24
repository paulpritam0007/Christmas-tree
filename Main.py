from flask import Flask, render_template_string

app = Flask(__name__)

# Home page with Christmas tree
HOME_TEMPLATE = """
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Merry Christmas My Love</title>
    <style>
        * {
            margin: 0;
            padding: 0;
            box-sizing: border-box;
        }
        
        body {
            background: linear-gradient(135deg, #1e3c72 0%, #2a5298 50%, #7e22ce 100%);
            min-height: 100vh;
            display: flex;
            flex-direction: column;
            justify-content: center;
            align-items: center;
            font-family: 'Georgia', serif;
            overflow: hidden;
            position: relative;
        }
        
        .sparkle {
            position: absolute;
            width: 3px;
            height: 3px;
            background: white;
            border-radius: 50%;
            animation: fall linear infinite;
            box-shadow: 0 0 10px white;
        }
        
        @keyframes fall {
            to {
                transform: translateY(100vh);
                opacity: 0;
            }
        }
        
        .container {
            text-align: center;
            z-index: 10;
            animation: fadeIn 1.5s ease-in;
        }
        
        @keyframes fadeIn {
            from { opacity: 0; transform: translateY(-20px); }
            to { opacity: 1; transform: translateY(0); }
        }
        
        h1 {
            color: #fff;
            font-size: 3em;
            margin-bottom: 30px;
            text-shadow: 2px 2px 20px rgba(255,215,0,0.8);
            animation: glow 2s ease-in-out infinite;
        }
        
        @keyframes glow {
            0%, 100% { text-shadow: 2px 2px 20px rgba(255,215,0,0.8); }
            50% { text-shadow: 2px 2px 30px rgba(255,215,0,1); }
        }
        
        .tree {
            position: relative;
            margin: 40px auto;
        }
        
        .tree-part {
            width: 0;
            height: 0;
            border-left: 60px solid transparent;
            border-right: 60px solid transparent;
            border-bottom: 100px solid #2d5016;
            margin: -20px auto;
            position: relative;
        }
        
        .tree-part:nth-child(2) {
            border-left: 80px solid transparent;
            border-right: 80px solid transparent;
            border-bottom: 120px solid #3d6b1f;
        }
        
        .tree-part:nth-child(3) {
            border-left: 100px solid transparent;
            border-right: 100px solid transparent;
            border-bottom: 140px solid #4d7c2f;
        }
        
        .trunk {
            width: 40px;
            height: 60px;
            background: #5c4033;
            margin: 0 auto;
            border-radius: 5px;
        }
        
        .star {
            position: absolute;
            top: -40px;
            left: 50%;
            transform: translateX(-50%);
            font-size: 50px;
            animation: rotateStar 3s linear infinite;
        }
        
        @keyframes rotateStar {
            from { transform: translateX(-50%) rotate(0deg); }
            to { transform: translateX(-50%) rotate(360deg); }
        }
        
        .light {
            position: absolute;
            width: 8px;
            height: 8px;
            border-radius: 50%;
            animation: blink 1s infinite;
        }
        
        @keyframes blink {
            0%, 100% { opacity: 1; }
            50% { opacity: 0.3; }
        }
        
        .btn {
            margin-top: 50px;
            padding: 20px 40px;
            font-size: 1.3em;
            background: linear-gradient(135deg, #ff6b6b, #ee5a6f);
            color: white;
            border: none;
            border-radius: 50px;
            cursor: pointer;
            box-shadow: 0 10px 30px rgba(255,107,107,0.4);
            transition: all 0.3s ease;
            font-weight: bold;
            text-decoration: none;
            display: inline-block;
        }
        
        .btn:hover {
            transform: translateY(-5px);
            box-shadow: 0 15px 40px rgba(255,107,107,0.6);
        }
        
        .btn:active {
            transform: translateY(-2px);
        }
    </style>
</head>
<body>
    <div class="container">
        <h1>🎄 Merry Christmas My Love 🎄</h1>
        
        <div class="tree">
            <div class="star">⭐</div>
            <div class="tree-part"></div>
            <div class="tree-part"></div>
            <div class="tree-part"></div>
            <div class="trunk"></div>
        </div>
        
        <a href="/cards" class="btn">Click here to get your present 🎁</a>
    </div>
    
    <script>
        // Create sparkles
        for (let i = 0; i < 100; i++) {
            const sparkle = document.createElement('div');
            sparkle.className = 'sparkle';
            sparkle.style.left = Math.random() * 100 + '%';
            sparkle.style.animationDuration = (Math.random() * 3 + 2) + 's';
            sparkle.style.animationDelay = Math.random() * 5 + 's';
            document.body.appendChild(sparkle);
        }
        
        // Add Christmas lights to tree
        const treeParts = document.querySelectorAll('.tree-part');
        const colors = ['#ff0000', '#00ff00', '#ffff00', '#0000ff', '#ff00ff'];
        
        treeParts.forEach((part, index) => {
            const numLights = 5 + index * 2;
            for (let i = 0; i < numLights; i++) {
                const light = document.createElement('div');
                light.className = 'light';
                light.style.background = colors[Math.floor(Math.random() * colors.length)];
                light.style.left = (10 + Math.random() * 80) + '%';
                light.style.top = (20 + Math.random() * 60) + '%';
                light.style.animationDelay = Math.random() * 1 + 's';
                light.style.boxShadow = `0 0 10px ${light.style.background}`;
                part.appendChild(light);
            }
        });
    </script>
</body>
</html>
"""

# Cards page
CARDS_TEMPLATE = """
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Your Special Gift</title>
    <style>
        * {
            margin: 0;
            padding: 0;
            box-sizing: border-box;
        }
        
        body {
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            min-height: 100vh;
            font-family: 'Georgia', serif;
            padding: 40px 20px;
        }
        
        .header {
            text-align: center;
            color: white;
            font-size: 2em;
            margin-bottom: 40px;
            text-shadow: 2px 2px 10px rgba(0,0,0,0.3);
            animation: fadeIn 1s ease-in;
        }
        
        @keyframes fadeIn {
            from { opacity: 0; }
            to { opacity: 1; }
        }
        
        .cards-container {
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(150px, 1fr));
            gap: 30px;
            max-width: 1200px;
            margin: 0 auto;
            padding: 20px;
        }
        
        .card {
            width: 100%;
            height: 200px;
            perspective: 1000px;
            cursor: pointer;
        }
        
        .card-inner {
            position: relative;
            width: 100%;
            height: 100%;
            transition: transform 0.8s;
            transform-style: preserve-3d;
        }
        
        .card.flipped .card-inner {
            transform: rotateY(180deg);
        }
        
        .card-front, .card-back {
            position: absolute;
            width: 100%;
            height: 100%;
            backface-visibility: hidden;
            border-radius: 15px;
            display: flex;
            justify-content: center;
            align-items: center;
            font-size: 1.5em;
            font-weight: bold;
            box-shadow: 0 10px 30px rgba(0,0,0,0.3);
        }
        
        .card-front {
            background: linear-gradient(135deg, #f093fb 0%, #f5576c 100%);
            color: white;
        }
        
        .card-back {
            background: linear-gradient(135deg, #4facfe 0%, #00f2fe 100%);
            color: white;
            transform: rotateY(180deg);
            font-size: 2em;
        }
        
        .card-back.italic {
            font-style: italic;
            font-size: 2.5em;
        }
        
        @media (max-width: 768px) {
            .cards-container {
                grid-template-columns: repeat(3, 1fr);
                gap: 15px;
            }
            
            .card {
                height: 150px;
            }
            
            .card-back {
                font-size: 1.5em;
            }
        }
    </style>
</head>
<body>
    <div class="header">Choose as per your choice ✨</div>
    
    <div class="cards-container">
        <div class="card" onclick="flipCard(this, 0)">
            <div class="card-inner">
                <div class="card-front">?</div>
                <div class="card-back">You</div>
            </div>
        </div>
        
        <div class="card" onclick="flipCard(this, 1)">
            <div class="card-inner">
                <div class="card-front">?</div>
                <div class="card-back">are</div>
            </div>
        </div>
        
        <div class="card" onclick="flipCard(this, 2)">
            <div class="card-inner">
                <div class="card-front">?</div>
                <div class="card-back">the</div>
            </div>
        </div>
        
        <div class="card" onclick="flipCard(this, 3)">
            <div class="card-inner">
                <div class="card-front">?</div>
                <div class="card-back">most</div>
            </div>
        </div>
        
        <div class="card" onclick="flipCard(this, 4)">
            <div class="card-inner">
                <div class="card-front">?</div>
                <div class="card-back">precious</div>
            </div>
        </div>
        
        <div class="card" onclick="flipCard(this, 5)">
            <div class="card-inner">
                <div class="card-front">?</div>
                <div class="card-back">gift</div>
            </div>
        </div>
        
        <div class="card" onclick="flipCard(this, 6)">
            <div class="card-inner">
                <div class="card-front">?</div>
                <div class="card-back">to</div>
            </div>
        </div>
        
        <div class="card" onclick="flipCard(this, 7)">
            <div class="card-inner">
                <div class="card-front">?</div>
                <div class="card-back">me</div>
            </div>
        </div>
        
        <div class="card" onclick="flipCard(this, 8)">
            <div class="card-inner">
                <div class="card-front">?</div>
                <div class="card-back italic">forever</div>
            </div>
        </div>
    </div>
    
    <script>
        let flippedCards = new Set();
        const totalCards = 9;
        
        function flipCard(card, index) {
            if (!card.classList.contains('flipped')) {
                card.classList.add('flipped');
                flippedCards.add(index);
                
                if (flippedCards.size === totalCards) {
                    setTimeout(() => {
                        window.location.href = '/message';
                    }, 1500);
                }
            }
        }
    </script>
</body>
</html>
"""

# Final message page
MESSAGE_TEMPLATE = """
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>My Heart to You</title>
    <style>
        * {
            margin: 0;
            padding: 0;
            box-sizing: border-box;
        }
        
        body {
            background: linear-gradient(135deg, #ffecd2 0%, #fcb69f 100%);
            min-height: 100vh;
            font-family: 'Georgia', serif;
            display: flex;
            justify-content: center;
            align-items: center;
            padding: 20px;
            position: relative;
        }
        
        .heart {
            position: absolute;
            width: 20px;
            height: 20px;
            background: #ff6b6b;
            transform: rotate(45deg);
            animation: float 6s infinite;
            opacity: 0;
        }
        
        .heart::before,
        .heart::after {
            content: '';
            position: absolute;
            width: 20px;
            height: 20px;
            background: #ff6b6b;
            border-radius: 50%;
        }
        
        .heart::before {
            left: -10px;
        }
        
        .heart::after {
            top: -10px;
        }
        
        @keyframes float {
            0% {
                transform: translateY(100vh) rotate(45deg);
                opacity: 1;
            }
            100% {
                transform: translateY(-100px) rotate(45deg);
                opacity: 0;
            }
        }
        
        .message-container {
            background: rgba(255, 255, 255, 0.95);
            padding: 60px 50px;
            border-radius: 30px;
            box-shadow: 0 20px 60px rgba(0,0,0,0.2);
            max-width: 800px;
            animation: slideIn 1s ease-out;
            position: relative;
        }
        
        @keyframes slideIn {
            from {
                opacity: 0;
                transform: translateY(50px);
            }
            to {
                opacity: 1;
                transform: translateY(0);
            }
        }
        
        .message {
            color: #333;
            line-height: 1.8;
            font-size: 1.2em;
            text-align: left;
            margin-bottom: 30px;
        }
        
        .message p {
            margin-bottom: 20px;
        }
        
        .message strong {
            color: #ff6b6b;
            font-size: 1.1em;
        }
        
        .author {
            text-align: right;
            font-style: italic;
            color: #666;
            font-size: 1em;
            margin-top: 30px;
            padding-top: 20px;
            border-top: 2px solid #ffd1d1;
        }
        
        @media (max-width: 768px) {
            .message-container {
                padding: 40px 30px;
            }
            
            .message {
                font-size: 1em;
            }
        }
    </style>
</head>
<body>
    <div class="message-container">
        <div class="message">
            <p>Hi there shona ma...</p>
            
            <p>I know Ami tomake kono gift dite paarni cause amr mental state e thik chilo na kichu din dhore then akhon tumi amr theke dure chole gele. Jano shona ma sotti bolchi amr jonno tomar eikhane thaka ta onek dorkar chilo but what to do. Still this is made by me to you with my all efforts so.. I hope you like it.</p>
            
            <p><strong>MERRY CHRISTMAS AMR SHONA MA!!!!!</strong></p>
            
            <p><strong>I LOVE YOU THE MOST FOREVER AND EVER AND EVER TILL DEATH.</strong></p>
            
            <p><strong>AFTER THAT I WILL LOVE YOU EVEN MORE, MY HONEY.</strong></p>
            
            <p>You are the sweetest, my darling.</p>
        </div>
        
        <div class="author">
            Author and written by: Your P.
        </div>
    </div>
    
    <script>
        // Create floating hearts
        setInterval(() => {
            const heart = document.createElement('div');
            heart.className = 'heart';
            heart.style.left = Math.random() * 100 + '%';
            heart.style.animationDuration = (Math.random() * 3 + 4) + 's';
            heart.style.width = heart.style.height = (Math.random() * 15 + 10) + 'px';
            document.body.appendChild(heart);
            
            setTimeout(() => heart.remove(), 7000);
        }, 300);
    </script>
</body>
</html>
"""

@app.route('/')
def home():
    return render_template_string(HOME_TEMPLATE)

@app.route('/cards')
def cards():
    return render_template_string(CARDS_TEMPLATE)

@app.route('/message')
def message():
    return render_template_string(MESSAGE_TEMPLATE)

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)
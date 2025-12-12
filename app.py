from flask import Flask, render_template, jsonify
import random
from datetime import datetime

app = Flask(__name__)

# Database jokes (có thể thay bằng API thật sau)
JOKES = [
    "Tại sao con cá heo không dùng Facebook? - Vì nó sợ mắc lưới!",
    "Máy tính nói với máy in: 'Gì cũng in, đồ đần!'",
    "Tại saa Python không bao giờ buồn? - Vì nó luôn có nhiều module!",
    "Lập trình viên đi vào quán bar: 'Cho tôi 1 byte!'",
    "Tại sao developer không thích thiên nhiên? - Quá nhiều bug!",
    "Cái gì mà developer thích nhất? - Code free và coffee free!",
    "Tại sao API đi khám bệnh? - Vì nó bị lỗi 404!",
    "Git hỏi GitHub: 'Anh commit chưa?'",
    "Flask nói với Django: 'Tôi nhẹ hơn anh nhiều!'",
]

FACTS = [
    "🐍 Python được đặt tên theo chương trình hài 'Monty Python'",
    "🚀 Bạn có thể chạy Flask app free trên Render!",
    "🎯 Flask chỉ có ~50KB khi mới cài đặt",
    "😄 Cười 10 phút mỗi ngày giúp giảm stress",
    "💡 Render cung cấp 750 giờ free mỗi tháng",
    "🐧 Hầu hết các server cloud đều chạy Linux",
    "🚢 Docker được tạo ra bởi một developer người Pháp",
]

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/api/joke')
def get_joke():
    joke = random.choice(JOKES)
    return jsonify({
        'joke': joke,
        'timestamp': datetime.now().strftime('%H:%M:%S'),
        'total_jokes': len(JOKES)
    })

@app.route('/api/fact')
def get_fact():
    fact = random.choice(FACTS)
    return jsonify({
        'fact': fact,
        'emoji': random.choice(['✨', '🎉', '🤓', '🚀', '🎯'])
    })

@app.route('/api/lucky-number')
def lucky_number():
    numbers = [random.randint(1, 100) for _ in range(6)]
    return jsonify({
        'numbers': numbers,
        'message': 'Con số may mắn hôm nay của bạn!',
        'suggestion': 'Mua thử xổ số 😉'
    })

@app.route('/api/fortune')
def fortune():
    fortunes = [
        "Hôm nay bạn sẽ gặp may với code!",
        "Một PR mới sẽ được merge!",
        "Bug sẽ tự động fix! (ước thế)",
        "Bạn sẽ học được điều mới về Flask!",
        "Coffee và code - perfect match!",
    ]
    return jsonify({
        'fortune': random.choice(fortunes),
        'emoji': random.choice(['🔮', '🌟', '🍀', '🎴', '💫'])
    })

@app.route('/health')
def health():
    return jsonify({
        'status': 'healthy',
        'service': 'Fun Flask App',
        'jokes_count': len(JOKES),
        'uptime': '24/7 on Render!'
    })

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)
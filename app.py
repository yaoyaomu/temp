from flask import Flask, render_template, jsonify
import random

app = Flask(__name__)

# 抽签结果池（可自定义）
FORTUNES = [
    "大吉", "中吉", "小吉", "末吉", "凶", "大凶",
    "运势爆棚！", "今天适合躺平", "小心破财", "桃花旺盛",
    "诸事顺利", "宜出门远行", "不宜投资", "贵人相助"
]

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/draw')
def draw():
    result = random.choice(FORTUNES)
    return jsonify({"fortune": result})

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)
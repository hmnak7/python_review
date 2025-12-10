from flask import Flask, render_template

app = Flask(__name__)

@app.route('/')
def index():
    emojis = {
    'trophy': '🏆',
    'star': '⭐',
    'heart': '❤️',
    'check': '✅',
    'warning': '⚠️',
    'rocket': '🚀',
    'fire': '🔥',
    'clock': '⏰',
    'smile': '😊',
    'thumbs_up': '👍',
    'new': '🆕',
    'pencil': '✏️'
}
    return render_template('index.html', emojis=emojis )

@app.route('/todo')
def todo():
    tasks = [
        {'title': '중요한 작업', 'priority': 'high'},
        {'title': '일반 작업', 'priority': 'medium'},
        {'title': '간단한 작업', 'priority': 'low'},
        {'title': '완료된 작업', 'status': 'completed'}
    ]
    return render_template('tasks.html', tasks=tasks)

@app.route('/noti')
def notifications():
    notifications = [
        {'type': 'success', 'message': '작업이 성공적으로 완료되었습니다.'},
        {'type': 'warning', 'message': '주의가 필요한 상황입니다.'},
        {'type': 'error', 'message': '오류가 발생했습니다.'},
        {'type': 'info', 'message': '새로운 업데이트가 있습니다.'}
    ]

    emojis = {
        'bell': '🔔️',
        'success': '✅️',
        'warning': '⚠️️',
        'error': '❌️',
        'info': 'ℹ️️'
    }

    return render_template('noti.html', notifications=notifications, emojis=emojis)

if __name__ == '__main__':
    app.run(port=5001, debug=True)
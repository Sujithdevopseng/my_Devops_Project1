from flask import Flask

app = Flask(__name__)

@app.route('/')
def home():
    return '''
    <html>
        <body style="background-color:#0d1117; color:#00ff00; font-family:monospace; text-align:center; padding:50px;">
            <h1>🚀 Welcome to Sujith's DevOps Journey!</h1>
            <p>✅ Code Written</p>
            <p>✅ Dockerfile Created</p>
            <p>✅ Jenkinsfile Ready</p>
            <p>✅ EC2 Deployed</p>
            <h2>🎉 Sujith is now a DevOps Engineer! 🎉</h2>
        </body>
    </html>
    '''

if__name__ == '__main__':
app.run(host='0.0.0.0', port=8000)
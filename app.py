from flask import Flask, request
from twilio.twiml.voice_response import VoiceResponse

app = Flask(__name__)

@app.route('/voice', methods=['POST'])
def voice():
    resp = VoiceResponse()
    resp.say("Hello! This is the Salsa and Sabor AI voice agent. How can I help you today?")
    return str(resp)

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=10000)

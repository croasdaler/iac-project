from flask import Flask, request
from markupsafe import escape

app = Flask(__name__)
app.jinja_env.keep_trailing_newline = True

def blood_pressure(sys, dia):
    if sys >= 180 or dia >= 120:
		return "Hypertensive Emergency"
    elif sys >= 140 or dia >= 90:
		return "Stage 2 Hypertension"
    elif (sys >= 130 and sys <= 139) or (dia >= 80 and dia <= 89):
		return "Stage 1 Hypertension"
    elif (sys >= 120 and sys <= 129) and dia < 80:
		return "Elevated"
    else:
        return "Normal"
    


@app.route("/")
def index():
	return "<p>Hi! This is the index page for my web app!</p>\n"

@app.route("/health")
def health():
	message = ""
	err = False
	try:
		sys = int(escape(request.args.get("sys")))
		dia = int(escape(request.args.get("dia")))
	except:
		message = "<p>This is a blood pressure checker. Please make a request to /health?sys=[SYSTOLIC]&dia=[DIASTOLIC], where [SYSTOLIC] and [DIASTOLIC] are integers.</p>\n"
		err = True
	
	if err:
		return message

	message = f"<p>Your blood pressure status is probably: {blood_pressure(sys, dia)}</p>\n"
	return message + "<p>NOTE: This is for educational purposes only, do not use as valid medical advice. Talk to a doctor instead.</p>\n"

if __name__ == "__main__":
	app.run(host="0.0.0.0", port=5000)

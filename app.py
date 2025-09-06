from flask import Flask, render_template, request, redirect, flash
from supabase import create_client, Client
import os
from dotenv import load_dotenv

load_dotenv()

app = Flask(__name__)


SUPABASE_URL = "https://jreamcxgoxvvdgozqngr.supabase.co"
SUPABASE_KEY = "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJpc3MiOiJzdXBhYmFzZSIsInJlZiI6ImpyZWFtY3hnb3h2dmRnb3pxbmdyIiwicm9sZSI6ImFub24iLCJpYXQiOjE3NTcxOTg2NjYsImV4cCI6MjA3Mjc3NDY2Nn0.QJGo_Lko-5WiYXs28b5ZJnnkXS3q4C-SbFQluUCYosk"
print("SUPABASE_URL:", SUPABASE_URL)
print("SUPABASE_KEY:", SUPABASE_KEY)
supabase: Client = create_client(SUPABASE_URL, SUPABASE_KEY)

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def index():
	if request.method == "POST":
		name = request.form.get("name")
		phone = request.form.get("phone")
		email = request.form.get("email")
		brand = request.form.get("brand")
		product = request.form.get("product")
		budget = request.form.get("budget")


        # إرسال البيانات إلى Supabase
		data = {
			"name": name,
			"phone": phone,
			"email": email,
			"brand": brand,
			"product": product,
			"budget": budget,
		}

		try:
			supabase.table("digital").insert(data).execute()
		except Exception as e:
			print("Supabase error:", e)

		return redirect("/")
	return render_template("index.html")


if __name__ == '__main__':
	app.run(debug=True,host="0.0.0.0")
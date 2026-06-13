from flask import Flask, render_template, request, redirect
from service import TaskService
from datetime import datetime

app = Flask(__name__)

task_service = TaskService()

@app.route("/")
def index():
    tasks = task_service.get_all()
    return render_template("index.html", tasks=tasks)

@app.route("/add", methods=["POST"])
def add():
    title = request.form.get("task")
    start_date = request.form.get("start_date")
    end_date = request.form.get("end_date")

    if title and start_date and end_date:
        start = datetime.strptime(start_date, "%Y-%m-%d").strftime("%d %B %Y")
        end = datetime.strptime(end_date, "%Y-%m-%d").strftime("%d %B %Y")
        deadline = f"{start} - {end}"
        task_service.add_task(title, deadline)

    return redirect("/")

@app.route("/delete/<int:index>")
def delete(index):
    task_service.delete_task(index)
    return redirect("/")

if __name__ == "__main__":
    app.run(debug=True)
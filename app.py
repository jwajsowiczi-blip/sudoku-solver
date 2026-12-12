from flask import Flask, render_template, request
from math import sqrt, floor, ceil

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def index():

    if request.method == "POST":

        size = int(request.form.get("size"))

        sudoku = []

        for row in range(size):
            current_row = []

            for col in range(size):
                value = request.form.get(f"cell_{row}_{col}")
                current_row.append(int(value) if value else 0)

            sudoku.append(current_row)

        result = sudoku_solver(sudoku)

        return render_template(
            "index.html",
            sudoku=sudoku,
            size=size,
            solved=result
        )

    return render_template("index.html")

def sudoku_solver(sudoku):

    rows = len(sudoku)
    collumns = len(sudoku[0])
    finished = True

    for row in range(0, rows):
        for collumn in range(0, collumns):
            if sudoku[row][collumn] == 0:
                finished = False

    if finished:
        return True

    for row in range(0, rows):
        for collumn in range(0, collumns):

            if sudoku[row][collumn] != 0:
                continue

            for number in range(1, rows + 1):
                valid = True

                if number in sudoku[row]:
                    continue

                for i in range(rows):
                    if number == sudoku[i][collumn]:
                        valid = False
                        break

                box_size = int(sqrt(rows))

                square_row = (row // box_size) * box_size
                square_column = (collumn // box_size) * box_size

                for i in range(square_row, square_row + box_size):
                    for j in range(square_column, square_column + box_size):
                        if sudoku[i][j] == number:
                            valid = False

                if not valid:
                    continue

                sudoku[row][collumn] = number

                if sudoku_solver(sudoku):
                    return True

                sudoku[row][collumn] = 0

            return False

    return True

                
                





if __name__ == "__main__":
    print("NEW VERSION OF APP.PY IS RUNNING")
    app.run(debug=True, use_reloader= False, port=5001)
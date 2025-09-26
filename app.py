from flask import Flask, jsonify, request

app = Flask(__name__)

# 模擬的學生數據
students = [
    {"id": 1, "name": "Alice", "age": 20},
    {"id": 2, "name": "Bob", "age": 22},
    {"id": 3, "name": "Charlie", "age": 23}
]

# 獲取所有學生
@app.route('/students', methods=['GET'])
def get_students():
    return jsonify(students)

# 獲取單個學生
@app.route('/students/<int:student_id>', methods=['GET'])
def get_student(student_id):
    student = next((s for s in students if s["id"] == student_id), None)
    if student:
        return jsonify(student)
    return jsonify({"error": "Student not found"}), 404

# 新增學生
@app.route('/students', methods=['POST'])
def add_student():
    new_student = request.get_json()
    new_student["id"] = max(s["id"] for s in students) + 1 if students else 1
    students.append(new_student)
    return jsonify(new_student), 201

# 更新學生
@app.route('/students/<int:student_id>', methods=['PUT'])
def update_student(student_id):
    student = next((s for s in students if s["id"] == student_id), None)
    if student:
        data = request.get_json()
        student.update(data)
        return jsonify(student)
    return jsonify({"error": "Student not found"}), 404

# 刪除學生
@app.route('/students/<int:student_id>', methods=['DELETE'])
def delete_student(student_id):
    global students
    students = [s for s in students if s["id"] != student_id]
    return jsonify({"message": "Student deleted"})

if __name__ == '__main__':
    app.run(debug=True)
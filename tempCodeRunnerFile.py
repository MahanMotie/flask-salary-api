pip install -r requirements.txt



from flask import Flask, jsonify
import pandas as pd

app = Flask(__name__)

# بارگذاری فایل CSV
df = pd.read_csv('dataset_with_real_salary_2.csv')
data = df.to_dict(orient='records')

# همه داده‌ها
@app.route('/api/employees', methods=['GET'])
def get_all_employees():
    return jsonify(data)

# یک کارمند خاص
@app.route('/api/employees/<int:employee_id>', methods=['GET'])
def get_employee_by_id(employee_id):
    employee = next((x for x in data if x['ID'] == employee_id), None)
    if employee:
        return jsonify(employee)
    return jsonify({'error': 'Employee not found'}), 404

# فیلتر بر اساس شهر
@app.route('/api/employees/city/<string:city>', methods=['GET'])
def get_by_city(city):
    filtered = [x for x in data if str(x['City']).lower() == city.lower()]
    return jsonify(filtered)

# فیلتر بر اساس جنسیت
@app.route('/api/employees/gender/<string:gender>', methods=['GET'])
def get_by_gender(gender):
    filtered = [x for x in data if str(x['Gender']).lower() == gender.lower()]
    return jsonify(filtered)

# فیلتر حقوق بالاتر از عدد خاص
@app.route('/api/employees/salary/above/<int:amount>', methods=['GET'])
def get_by_salary(amount):
    filtered = [x for x in data if float(x['real_salary']) > amount]
    return jsonify(filtered)

# فیلتر بنچ‌شده‌ها
@app.route('/api/employees/benched', methods=['GET'])
def get_benched():
    filtered = [x for x in data if str(x['EverBenched']).lower() == 'yes']
    return jsonify(filtered)

# فیلتر تجربه بالاتر از عدد خاص
@app.route('/api/employees/experience/above/<float:years>', methods=['GET'])
def get_by_experience(years):
    filtered = [x for x in data if float(x['ExperienceInCurrentDomain']) > years]
    return jsonify(filtered)

if __name__ == '__main__':
    app.run(debug=True)

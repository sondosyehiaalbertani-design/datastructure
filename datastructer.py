
#انشاء قائمه تحتوي ع 5 طلاب في صفي
students = ["basma", "nora", "sondos", "hadeel", "alaa"]

#اضافه اسمي الى القائمه
students.append("safiah")

#حذف اسم طالب من القائمه
students.remove("nora")

#طباعه عدد الطلاب في النهايه
print("students liste:", students)



#انشاء قاموس dictionary باسم student_info
student_info = {

    "name": "soha",
    "university number": 3557897543 ,
    "major": "design",
    "level": 4
}

#اضافه مفتاح جديد gpa ونضع الرقم التقديري 
student_info["gpa"] = 90.0

#طباعه القاموس
print("student_info:", student_info)

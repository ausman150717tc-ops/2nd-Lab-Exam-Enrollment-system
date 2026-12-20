class Enrollment:
    def __init__(self):
        self.enrollments = {}

    def enroll_student(self, student_id, subject):
        if student_id not in self.enrollments:
            self.enrollments[student_id] = []

        if subject in self.enrollments[student_id]:
            print("Student is already enrolled in this subject.")
        else:
            self.enrollments[student_id].append(subject)
            print("Student successfully enrolled in", subject)

    def view_enrollments(self, student_id):
        if student_id not in self.enrollments:
            print("No enrolled subjects found.")
        else:
            print("Enrolled Subjects:")
            for subject in self.enrollments[student_id]:
                print("-", subject)
    def drop_subject(self, student_id, subject):
        if student_id not in self.enrollments:
           print("No enrollment found.")
        elif subject not in self.enrollments[student_id]:
           print("Subject not found.")
        else:
            self.enrollments[student_id].remove(subject)
            print("Subject successfully dropped.")
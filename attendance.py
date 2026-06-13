# Initialize counters
total_students = 0
present_count = 0
absent_count = 0

# Read attendance file
with open("attendance.txt", "r") as file:
    for line in file:
        total_students += 1
        name, status = line.strip().split(",")

        if status == "Present":
            present_count += 1
        elif status == "Absent":
            absent_count += 1

# Write report to file
with open("report.txt", "w") as report:
    report.write("Attendance Report\n")
    report.write("-----------------\n")
    report.write(f"Total Students : {total_students}\n")
    report.write(f"Present Students : {present_count}\n")
    report.write(f"Absent Students : {absent_count}\n")

print("Report generated successfully!")
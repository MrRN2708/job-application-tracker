jobs = []

def add_job():
  company=input("Enter the company name: ")
  role=input("Enter the job role: ")
  status=input("Enter the status (Applied/Interviewed/Rejected): ")
  job={
    "company": company,
    "role": role,
    "status":status
    }
  jobs.append(job)
  print("Successfully added the job!\n")

def view_jobs():
  if not jobs:
    print("No jobs added.\n")
    return
  for idx, job in enumerate(jobs, start=1):
    print(f"{idx}.{job['company']} - {job['role']} ({job['status']})")
  print()

def main(): 
  while True:
    print("JOB APPLICATION TRACKER")
    print("1. Add job")
    print("2. View  job")
    print("3. Exit")
    choice=input("Choose an option: ")
    if choice=="1":
      add_job()
    elif choice=="2":
      view_jobs()
    elif choice=="3":
      print("Goodbye!")
      break
    else:
      print("Invalid choice!")

main()

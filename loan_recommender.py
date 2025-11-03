print("="*50)
print("---AI_BASED LOAN RECOMMENDER SYSTEM---")
print("="*50)
applicant_name=str(input("enter your name :"))
fuliza_limit=int(input("enter the fuliza limit :"))
monthly_salary=float(input("enter your salary :"))
CRB_status=str(input("enter your status(listed/not listed) :"))
loan_category=("platinum","gold loan","silver loan","not eligible")

if fuliza_limit<0 and monthly_salary<0:
    print("you are eligible")
    exit()

if fuliza_limit>10000:
    if monthly_salary>50000:
        loan_category="platinum loan"
        maximum_loan_limit="1,000,000"
        CRB_status="Not listed"
        Remarks="Excellent borrower"
elif 5000== fuliza_limit<=10000:
    if monthly_salary ==30000 and monthly_salary<= 50000:
        loan_category="gold loan"
        maximum_loan_limit="500,000"
        CRB_status="Not listed"
        Remarks="Reliable borrower"
elif fuliza_limit<5000:
    if monthly_salary<30000:
        loan_category="silver loan"
        maximum_loan_limit="100,000"
        CRB_status="not listed"
        Remarks="fair borrower"
else:
    fuliza_limit<0
    monthly_salary<0
    CRB_status="listed"
    loan_category="Not Eligible"
    maximum_loan_limit="0"
    Remarks="CRB issues detected"


print("_______________")
print("Applicant:",applicant_name)
print("fuliza limit:",fuliza_limit)
print("salary:",monthly_salary)
print("CRB status:",CRB_status)
print("loan category:",loan_category)
print("Maximum_loan_limit:",maximum_loan_limit)
print("Remarks:",Remarks)
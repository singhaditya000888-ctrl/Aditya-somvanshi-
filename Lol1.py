from abc import ABC, abstractmethod


class PatientBill(ABC):

    def __init__(self, patient_name, days_stayed, daily_charge):
        self.patient_name = patient_name
        self.days_stayed = days_stayed
        self.daily_charge = daily_charge

    @abstractmethod
    def calculate_final_bill(self):
        pass


class GeneralWardPatient(PatientBill):

    def __init__(self, patient_name, days_stayed, daily_charge):
        super().__init__(patient_name, days_stayed, daily_charge)

    def calculate_final_bill(self):
        total_Bill = (self.days_stayed * self.daily_charge) + 500
        return total_Bill


class IcuPatient(PatientBill):

    def __init__(
        self, patient_name, days_stayed, daily_charge, ventilator_support=True
    ):
        super().__init__(patient_name, days_stayed, daily_charge)
        self.ventilator_support = ventilator_support

    def calculate_final_bill(self):
        base_charge = (self.days_stayed * self.daily_charge) + 2000
        if self.ventilator_support:
            ventilator_charge = (15 / 100) * base_charge
            total_Bill = base_charge + ventilator_charge
        else:
            total_Bill = base_charge

        return total_Bill  


class InsuranceAccount:

    def __init__(self, policy_number, covered_limit): 
        self.policy_number = policy_number
        self.__covered_limit = covered_limit  

    def get_coverage_limit(self):
        return self.__covered_limit

    def process_claim(self, patient_bill_object):
        total_Bill = patient_bill_object.calculate_final_bill()

        if total_Bill <= self.__covered_limit:
            self.__covered_limit -= total_Bill
            print(
                f"✅ Claim Approved for {patient_bill_object.patient_name}! Amount Paid: ₹{total_Bill:.2f} | Remaining Coverage: ₹{self.__covered_limit:.2f}"
            )
        else:
            print(
                f"❌ Claim Rejected for {patient_bill_object.patient_name}! Bill: ₹{total_Bill:.2f} Exceeds Coverage Limit: ₹{self.__covered_limit:.2f}"
            )


if __name__ == "__main__":
    print("=== 🏥 HOSPITAL BILLING ENGINE INITIALIZED ===\n")

    insurance = InsuranceAccount("POL-998877", 25000)
    print(
        f"💳 Policy: {insurance.policy_number} | Limit: ₹{insurance.get_coverage_limit()}\n"
    )

    p1 = GeneralWardPatient("Rahul", days_stayed=3, daily_charge=2000)
    p2 = IcuPatient(
        "Vikram", days_stayed=4, daily_charge=3000, ventilator_support=True
    )
    p3 = IcuPatient(
        "Amit", days_stayed=5, daily_charge=4000, ventilator_support=True
    )

    print("--- 📌 PROCESSING CLAIM 1 (General Ward) ---")
    insurance.process_claim(p1)
    print(f"Current Limit: ₹{insurance.get_coverage_limit()}\n")

    print("--- 📌 PROCESSING CLAIM 2 (ICU Ward) ---")
    insurance.process_claim(p2)
    print(f"Current Limit: ₹{insurance.get_coverage_limit()}\n")

    print("--- 📌 PROCESSING CLAIM 3 (Excess Amount Test) ---")
    insurance.process_claim(p3)

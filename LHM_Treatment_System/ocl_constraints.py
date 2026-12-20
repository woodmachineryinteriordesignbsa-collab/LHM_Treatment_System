"""
OCL BUSINESS RULES AND EQUIVALENT PYTHON VALIDATION

Model assumptions:
- A Patient can submit zero or more AppointmentRequests.
- Each TreatmentCourse belongs to exactly one Patient.
- Each TreatmentCourse must have one Practitioner before initiation.
- A TreatmentCourse must have a medical record and cost estimate before initiation.
- A TreatmentCourse can only be initiated after patient agreement.

The OCL expressions below are written as specification examples.
The functions in this file implement equivalent checks in Python.
"""

# ---------------- OCL SPECIFICATION ----------------
#
# Context AppointmentRequest
# inv ValidStatus:
#   Set{'Pending', 'Approved', 'Cancelled'}->includes(self.status)
#
# Context TreatmentCourse
# inv ValidStatus:
#   Set{'Pending', 'Initiated', 'Cancelled'}->includes(self.status)
#
# inv PatientMatchesAppointment:
#   self.appointmentRequest.patientId = self.patient.personId
#
# inv PractitionerRequiredForInitiation:
#   self.status = 'Initiated' implies self.practitioner <> null
#
# inv MedicalRecordRequiredForInitiation:
#   self.status = 'Initiated' implies self.medicalRecord <> null
#
# inv CostEstimateRequiredForInitiation:
#   self.status = 'Initiated' implies self.costEstimate <> null
#
# inv AgreementRequiredForInitiation:
#   self.status = 'Initiated' implies self.agreementRecorded = true
#
# Context TreatmentCourse::initiateCourse()
# pre PractitionerAllocated:
#   self.practitioner <> null
# pre MedicalRecordAvailable:
#   self.medicalRecord <> null
# pre CostEstimateAvailable:
#   self.costEstimate <> null
# pre PatientAgreed:
#   self.agreementRecorded = true
# post CourseInitiated:
#   self.status = 'Initiated'
#
# Context AppointmentRequest::updateStatus(newStatus : String)
# pre ValidNewStatus:
#   Set{'Pending', 'Approved', 'Cancelled'}->includes(newStatus)
# post StatusUpdated:
#   self.status = newStatus
#
# Context CostEstimate
# inv NonNegativeAmount:
#   self.amount >= 0
# ---------------------------------------------------


VALID_APPOINTMENT_STATUSES = {"Pending", "Approved", "Cancelled"}
VALID_TREATMENT_STATUSES = {"Pending", "Initiated", "Cancelled"}


def validate_appointment_status(status):
    """Equivalent Python check for AppointmentRequest::ValidStatus."""
    if status not in VALID_APPOINTMENT_STATUSES:
        raise ValueError("Invalid appointment status")
    return True


def validate_patient_appointment_match(patient, appointment_request):
    """Checks that an appointment request belongs to the given patient."""
    if appointment_request.patient_id != patient.person_id:
        raise ValueError("Appointment request belongs to another patient")
    return True


def validate_treatment_course_before_initiation(course):
    """Checks all preconditions required to initiate a treatment course."""
    if course.practitioner is None:
        raise ValueError("A practitioner must be allocated")
    if course.medical_record is None:
        raise ValueError("Medical history must be available")
    if course.cost_estimate is None:
        raise ValueError("A cost estimate must be provided")
    if not course.agreement_recorded:
        raise ValueError("Patient agreement is required")
    return True


def validate_cost_estimate(cost_estimate):
    """Checks that an estimate has a non-negative amount."""
    if cost_estimate.amount < 0:
        raise ValueError("Cost estimate cannot be negative")
    return True

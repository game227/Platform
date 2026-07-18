from django.test import SimpleTestCase

from apps.subjects.forms import SubjectForm
from apps.subjects.selectors import SubjectSelector
from apps.subjects.services import SubjectService
from apps.subjects.validators import validate_subject_name


class SubjectArchitectureTests(SimpleTestCase):
    def test_service_and_selector_are_importable(self):
        service = SubjectService()
        selector = SubjectSelector()

        self.assertIsNotNone(service)
        self.assertIsNotNone(selector)

    def test_form_and_validator_are_available(self):
        form = SubjectForm()
        self.assertIn('name', form.fields)

        with self.assertRaises(Exception):
            validate_subject_name('')

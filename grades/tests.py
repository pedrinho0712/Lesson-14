from django.test import TestCase, Client
from django.urls import reverse

from .models import Course, Student
from .utils import is_passing


# Test Python helper functions
class UtilityTests(TestCase):

    # A passing grade should return True
    def test_passing_grade(self):

        self.assertTrue(is_passing(90))


    # A failing grade should return False
    def test_failing_grade(self):

        self.assertFalse(is_passing(40))


    # Negative grades should raise an error
    def test_negative_grade(self):

        with self.assertRaises(ValueError):

            is_passing(-10)


# Test Django models
class StudentModelTests(TestCase):

    def setUp(self):

        # Create a course before each test
        self.course = Course.objects.create(
            name="IT 140"
        )

        # Create a student linked to the course
        self.student = Student.objects.create(
            student_name="Pedro",
            grade=95,
            comments="Excellent student",
            course=self.course
        )


    # Test if student fields were saved correctly
    def test_student_fields(self):

        self.assertEqual(
            self.student.student_name,
            "Pedro"
        )

        self.assertEqual(
            self.student.grade,
            95
        )


    # Test __str__ method
    def test_student_string(self):

        self.assertEqual(
            str(self.student),
            "Pedro - IT 140"
        )


    # Test ForeignKey relationship
    def test_course_relationship(self):

        self.assertEqual(
            self.student.course.name,
            "IT 140"
        )


# Test Django views
class ViewTests(TestCase):

    def setUp(self):

        self.client = Client()

        # Create course
        self.course = Course.objects.create(
            name="IT 140"
        )

        # Create student
        Student.objects.create(
            student_name="Pedro",
            grade=95,
            comments="Excellent",
            course=self.course
        )


    # Test homepage loads correctly
    def test_index_page(self):

        response = self.client.get('/')

        self.assertEqual(
            response.status_code,
            200
        )


    # Test API returns student data
    def test_student_in_api(self):

        response = self.client.get('/api/students/')

        self.assertEqual(
            response.status_code,
            200
        )

        self.assertIn(
            "Pedro",
            response.content.decode()
        )


    # Test add form redirects correctly
    def test_add_student_redirect(self):

        response = self.client.post(
            reverse('grades:add'),
            {
                'student_name': 'John',
                'grade': 88,
                'comments': 'Good work',
                'course': self.course.id
            }
        )

        self.assertEqual(
            response.status_code,
            302
        )
import json
from django.core.management.base import BaseCommand
from questions.models import Question

class Command(BaseCommand):
    help = "Import questions from JSON file"

    def add_arguments(self, parser):
        parser.add_argument('json_file', type=str, help="Path to JSON file")

    def handle(self, *args, **kwargs):
        json_file = kwargs['json_file']

        try:
            with open(json_file, 'r', encoding='utf-8') as f:
                data = json.load(f)

            for item in data:
                Question.objects.create(
                    question_text=item['question_text'],
                    option1=item['option1'],
                    option2=item['option2'],
                    option3=item['option3'],
                    option4=item['option4'],
                    correct_answer=item['correct_answer']
                )

            self.stdout.write(self.style.SUCCESS("Questions imported successfully!"))

        except Exception as e:
            self.stdout.write(self.style.ERROR(f"Error: {e}"))

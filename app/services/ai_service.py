from app.repositories.paper_repository import PaperRepository
from app.services.gemini_service import GeminiService
from flask import current_app
from app.repositories.summary_reposiory import SummaryRepository
from app.models.summary import Summary
from app.repositories.flashcard_repository import FlashcardRepository
from app.models.flashcard import Flashcard
from app.models.quiz import Quiz
from app.repositories.quiz_repository import QuizRepository
import json

class AIService:
    @staticmethod
    def generate_summary(paper_id):
        paper= PaperRepository.get_by_id(paper_id)
        if not paper:
            return False, "Paper not found", None, 404
        print("1. Paper found")

        existing_summary=SummaryRepository.get_by_paper_id(paper_id)
        if existing_summary:
            return True, "Summary retrieved successfully", existing_summary.content, 200
        if not paper.extracted_text:
            return False, "No text found in paper", None, 400

        prompt = f"""
You are an expert research assistant.

Read the following academic paper and write a clear, well-structured summary.

Your summary should include:

- The main objective
- Key methods
- Important findings
- The overall conclusion

Keep the summary concise and easy to understand.

Paper:
{paper.extracted_text}
"""
        success, result= GeminiService.generate(prompt)
        print("Gemini success:", success)
        print("Gemini result:", result[:200] if isinstance(result, str) else result)
        if not success:
            return False, result, None, 500
        summary= Summary(paper_id=paper.id, content=result, model=current_app.config["GEMINI_MODEL"])
        saved_summary= SummaryRepository.create(summary)
        print("7. About to return")
        return (True, "Summary generated successfully", saved_summary.content , 200)

    @staticmethod
    def ask_question(paper_id, question):
        paper=PaperRepository.get_by_id(paper_id)
        summary=SummaryRepository.get_by_paper_id(paper_id)
        summary_text= summary.content if summary else "No summary available."
        if not paper:
            return False, "Paper not found", None, 404
        if not paper.extracted_text:
            return False, "No extracted text found", None, 400

        prompt = f"""
        You are Omnivyra AI, an expert academic research assistant.
        You will be given:
        1. A summary of the paper.
        2. The full extracted text of the paper.
        3. The user's question.

        Instructions:
        - Read the summary first to understand the paper.
        - Then search the full paper for the answer.
        - Answer ONLY using information contained in the paper.
        - If the answer is implied but not stated verbatim, infer it from the paper.
        - If the information truly does not exist in the paper, reply:
        "I couldn't find that information in the paper."

        Summary:
        {summary_text}

        Research Paper:
        {paper.extracted_text}

        Question:
        {question}

        Answer:
        """

        success, result= GeminiService.generate(prompt)
        if not success:
            return False, result, None, 500
        return True, "Answer generated successfully.", result, 200

    @staticmethod
    def generate_flashcards(paper_id):
        paper=PaperRepository.get_by_id(paper_id)
        if not paper:
            return False, "Paper not found", None, 404

        existing_flashcards= FlashcardRepository.get_by_paper_id(paper_id)
        if existing_flashcards:
            return (
                True, 
                "Flashcards retrieved successfully",
                [card.to_dict() for card in existing_flashcards],
                200
            )
        if not paper.extracted_text:
            return False, "No content found", None, 400

        prompt = f"""
        You are an academic research assistant.

        Read the research paper below and generate exactly 10 flashcards.

        Return ONLY valid JSON.

        The format must be:

        [
        {{
            "question": "...",
            "answer": "...",
            "difficulty": "easy"
        }},
        {{
            "question": "...",
            "answer": "...",
            "difficulty": "medium"
        }}
        ]

        Rules:
        - Return exactly 10 flashcards.
        - Difficulty must be one of:
        easy
        medium
        hard
        - Do not include markdown.
        - Do not include explanations.
        - Return only JSON.

        Paper:
        {paper.extracted_text}
        """

        success, result= GeminiService.generate(prompt)
        if not success:
            return False, result, None, 500
        try:
            flashcards= json.loads(result)
        except json.JSONDecodeError:
            return False, "Gemini returned an invalid response.", None, 500
        flashcard_models= []
        # print(type(flashcards), flashcards[0])
        for card in flashcards:
            flashcard_models.append(
                paper_id= paper.id,
                question= card["question"],
                answer= card["answer"],
                difficulty= card["difficulty"]
            )
        saved_flashcards=FlashcardRepository.bulk_create(flashcard_models)
        return (True, "Flashcards generated successfully", [card.to_dict() for card in saved_flashcards], 200)
        

    @staticmethod
    def generate_quiz(paper_id):
        paper= PaperRepository.get_by_id(paper_id)
        if not paper:
            return False, "Paper not found.", None, 404
        existing_quizzes= QuizRepository.get_by_paper_id(paper_id)
        if existing_quizzes:
            return (
                True,
                "Quiz retrieved successfully.",
                [quiz.to_dict() for quiz in existing_quizzes],
                200
            )
        if not paper.extracted_text:
            return False, "No extracted text found", None, 400
        prompt = f"""
        You are an academic research assistant.

        Read the research paper below and generate exactly 10 multiple-choice quiz questions.

        Return ONLY valid JSON.

        Format:

        [
        {{
            "question": "...",
            "option_a": "...",
            "option_b": "...",
            "option_c": "...",
            "option_d": "...",
            "correct_answer": "A",
            "explanation": "...",
            "difficulty": "easy"
        }}
        ]

        Rules:
        - Generate exactly 10 questions.
        - Every question must have four options.
        - correct_answer must be one of: A, B, C or D.
        - difficulty must be one of: easy, medium or hard.
        - Do not include markdown.
        - Return only JSON.

        Paper:
        {paper.extracted_text}
        """
        success, result = GeminiService.generate(prompt)
        if not success:
            return False, result, None, 500
        try:
            quizzes= json.loads(result)
        except json.JSONDecodeError:
            return False, "Gemini returned an invalid response.", None, 500

        quiz_models = []

        for quiz in quizzes:

            quiz_models.append(
                Quiz(
                    paper_id=paper.id,
                    question=quiz["question"],
                    option_a=quiz["option_a"],
                    option_b=quiz["option_b"],
                    option_c=quiz["option_c"],
                    option_d=quiz["option_d"],
                    correct_answer=quiz["correct_answer"],
                    explanation=quiz["explanation"],
                    difficulty=quiz["difficulty"]
                )
            )
        saved_quizzes= QuizRepository.bulk_create(quiz_models)
        return (
            True,
            "Quiz generated successfully", 
            [quiz.to_dict() for  quiz in saved_quizzes]
        )   


    @staticmethod
    def generate_simple_explanation(paper_id):
        paper= PaperRepository.get_by_id(paper_id)

        if not paper:
            return False, "Paper not found.", None, 404
        if not paper.extracted_text:
            return False, "No extracted text found", None, 400

        prompt = f"""
        You are an exceptional teacher who explains difficult ideas in a simple way.

        Read the research paper below.

        Explain it as if you were teaching an intelligent 12-year-old student.

        Requirements:

        - Use simple everyday language.
        - Avoid academic jargon whenever possible.
        - If a technical word is necessary, explain it immediately.
        - Use short paragraphs.
        - Give simple real-life analogies whenever appropriate.
        - Focus on helping the reader truly understand the paper rather than merely summarizing it.
        - Keep the explanation engaging and conversational.

        Paper:

        {paper.extracted_text}
        """
        success, result= GeminiService.generate(prompt)
        if not success:
            return False, result, None, 500

        return (
            True,
            "Simple explanation generated successfully.",
            result,
            200
        )
# DAY 5 (25/12/26) – Structured Output: Flashcards and Quizzes

## Why free text breaks your code, and why apps need data with fixed fields
Free-form LLM prose changes phrasing, formatting, and field order unpredictably, which causes JSON parsers, database writes, and downstream logic to fail. Apps need fixed fields so every response has a guaranteed schema that code can safely read, type-check, and route.

## Pydantic models: describe the shape of the data you want, with a description for each field
A Pydantic model defines the expected structure, types, and constraints of your output as a Python class. Field descriptions act as targeted instructions that tell the model what each attribute means and how to populate it.

## `with_structured_output()`: the model returns your Pydantic object, not text
Binding a schema via `with_structured_output()` constrains generation to match your model and parses the result directly into an instantiated object. Instead of manually stripping markdown or calling `json.loads()`, your code immediately gets typed attributes.

## Checking the result: a field can still hold a wrong value, so validate what matters
Schema compliance only proves types match, not that the content is accurate, safe, or logically consistent. Add explicit business-rule checks, range/enum constraints, or retry/fallback logic on high-stakes fields before acting on them.

## Everyday uses: extracting fields from text, classifying input, making quizzes
Structured outputs shine whenever you need reliable handoffs between language and code, such as pulling dates, totals, or entities from documents. They are also ideal for routing support tickets or intents into categories and generating quizzes with fixed questions, options, and answer keys.
# Fitness AI Agent

A personalized health and fitness assistant powered by the Agno AI Agent framework. This application generates tailored dietary and fitness plans based on user inputs such as age, weight, height, activity level, dietary preferences, and fitness goals.

## Features

### Health Agent and Fitness Agent

The app features two specialized Agno AI agents:

- **Health Agent**: Expert in providing diet advice.
- **Fitness Agent**: Specialist in workout and fitness recommendations.

### Personalized Dietary Plans

- Generates detailed meal plans including breakfast, lunch, dinner, and snacks.
- Incorporates essential considerations like hydration, electrolytes, and fiber intake.
- Supports various dietary preferences such as Keto, Vegetarian, Low Carb, and more.

### Personalized Fitness Plans

- Provides customized exercise routines aligned with your fitness goals.
- Includes warm-ups, main workouts, and cool-downs.
- Offers actionable fitness tips and progress tracking advice.

### Interactive Q&A

- Allows users to ask follow-up questions about their personalized plans for ongoing support.

## Requirements

The application requires the following Python libraries:

- `agno`
- `google-generativeai`
- `streamlit`

Ensure these dependencies are installed via the `requirements.txt` file according to their specified versions.

## Prerequisites

Before running the application, obtain a free Gemini API Key from Google AI Studio: [https://aistudio.google.com/apikey](https://aistudio.google.com/apikey).

## How to Run

Follow these steps to set up and run the application:

1. **Clone the Repository**:

   ```bash
   git clone https://github.com/janvtatkare/Fitness-AI-Agent.git
   cd Fitness-AI-Agent
   ```

2. **Install Dependencies**:

   ```bash
   pip install -r requirements.txt
   ```

3. **Run the Streamlit App**:
   ```bash
   streamlit run health_agent.py
   ```

## Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

## License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

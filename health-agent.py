import streamlit as st
from agno.agent import Agent
from agno.models.google import Gemini


st.set_page_config(
    page_title="AI Health & Fitness Planner",
    page_icon="🏋️‍♂️",
    layout="wide",
    initial_sidebar_state="expanded"
)

st.markdown("""
    <style>
    .main {
        padding: 2rem;
    }
    .stButton>button {
        width: 100%;
        border-radius: 5px;
        height: 3em;
    }
    .success-box {
        padding: 1rem;
        border-radius: 0.5rem;
        background-color: #f0fff4;
        border: 1px solid #9ae6b4;
    }
    .warning-box {
        padding: 1rem;
        border-radius: 0.5rem;
        background-color: #fffaf0;
        border: 1px solid #fbd38d;
    }
    div[data-testid="stExpander"] div[role="button"] p {
        font-size: 1.1rem;
        font-weight: 600;
    }
    </style>
""", unsafe_allow_html=True)


def extract_content(run_response):
    if not run_response:
        return None

    content = getattr(run_response, "content", None)
    if content:
        return content

    return str(run_response)


def display_dietary_plan(plan_content):
    with st.expander("📋 Your Personalized Dietary Plan", expanded=True):
        col1, col2 = st.columns([2, 1])

        with col1:
            st.markdown("### 🎯 Why this plan works")
            st.info(plan_content.get("why_this_plan_works", "Information not available"))
            st.markdown("### 🍽️ Meal Plan")
            st.markdown(plan_content.get("meal_plan", "Plan not available"))

        with col2:
            st.markdown("### ⚠️ Important Considerations")
            considerations = plan_content.get("important_considerations", "").split('\n')
            for consideration in considerations:
                cleaned = consideration.strip().lstrip("-").strip()
                if cleaned:
                    st.warning(cleaned)


def display_fitness_plan(plan_content):
    with st.expander("💪 Your Personalized Fitness Plan", expanded=True):
        col1, col2 = st.columns([2, 1])

        with col1:
            st.markdown("### 🎯 Goals")
            st.success(plan_content.get("goals", "Goals not specified"))
            st.markdown("### 🏋️‍♂️ Exercise Routine")
            st.markdown(plan_content.get("routine", "Routine not available"))

        with col2:
            st.markdown("### 💡 Pro Tips")
            tips = plan_content.get("tips", "").split('\n')
            for tip in tips:
                cleaned = tip.strip().lstrip("-").strip()
                if cleaned:
                    st.info(cleaned)


def main():
    if 'dietary_plan' not in st.session_state:
        st.session_state.dietary_plan = {}
        st.session_state.fitness_plan = {}
        st.session_state.qa_pairs = []
        st.session_state.plans_generated = False

    st.title("🏋️‍♂️ AI Health & Fitness Planner")
    st.markdown("""
        <div style='background-color: #00008B; padding: 1rem; border-radius: 0.5rem; margin-bottom: 2rem; color: white;'>
        Get personalized dietary and fitness plans tailored to your goals and preferences.
        Our AI-powered system considers your unique profile to create the perfect plan for you.
        </div>
    """, unsafe_allow_html=True)

    with st.sidebar:
        st.header("🔑 API Configuration")
        gemini_api_key = st.text_input(
            "Gemini API Key",
            type="password",
            help="Enter your Gemini API key to access the service"
        )

        if not gemini_api_key:
            st.warning("⚠️ Please enter your Gemini API Key to proceed")
            st.markdown("[Get your API key here](https://aistudio.google.com/apikey)")
            return

        st.success("API Key accepted!")

    try:
        gemini_model = Gemini(id="gemini-2.5-flash", api_key=gemini_api_key)
    except Exception as e:
        st.error(f"❌ Error initializing Gemini model: {e}")
        return

    st.header("👤 Your Profile")

    col1, col2 = st.columns(2)

    with col1:
        age = st.number_input("Age", min_value=10, max_value=100, step=1, help="Enter your age")
        height = st.number_input("Height (cm)", min_value=100.0, max_value=250.0, step=0.1)
        activity_level = st.selectbox(
            "Activity Level",
            options=["Sedentary", "Lightly Active", "Moderately Active", "Very Active", "Extremely Active"],
            help="Choose your typical activity level"
        )
        dietary_preferences = st.selectbox(
            "Dietary Preferences",
            options=["Vegetarian", "Keto", "Gluten Free", "Low Carb", "Dairy Free"],
            help="Select your dietary preference"
        )

    with col2:
        weight = st.number_input("Weight (kg)", min_value=20.0, max_value=300.0, step=0.1)
        sex = st.selectbox("Sex", options=["Male", "Female", "Other"])
        fitness_goals = st.selectbox(
            "Fitness Goals",
            options=["Lose Weight", "Gain Muscle", "Endurance", "Stay Fit", "Strength Training"],
            help="What do you want to achieve?"
        )

    if st.button("🎯 Generate My Personalized Plan", use_container_width=True):
        with st.spinner("Creating your perfect health and fitness routine..."):
            try:
                dietary_agent = Agent(
                    name="Dietary Expert",
                    role="Provides personalized dietary recommendations",
                    model=gemini_model,
                    markdown=True,
                    instructions=[
                        "Consider the user's input, including dietary restrictions and preferences.",
                        "Suggest a detailed meal plan for the day, including breakfast, lunch, dinner, and snacks.",
                        "Provide a brief explanation of why the plan is suited to the user's goals.",
                        "Also include 4 concise health considerations as bullet points.",
                        "Return clear markdown.",
                    ]
                )

                fitness_agent = Agent(
                    name="Fitness Expert",
                    role="Provides personalized fitness recommendations",
                    model=gemini_model,
                    markdown=True,
                    instructions=[
                        "Provide exercises tailored to the user's goals.",
                        "Include warm-up, main workout, and cool-down exercises.",
                        "Explain the benefits of each recommended exercise.",
                        "Also include 4 concise fitness tips as bullet points.",
                        "Return clear markdown.",
                    ]
                )

                user_profile = f"""
Age: {age}
Weight: {weight} kg
Height: {height} cm
Sex: {sex}
Activity Level: {activity_level}
Dietary Preferences: {dietary_preferences}
Fitness Goals: {fitness_goals}
"""

                dietary_plan_response = dietary_agent.run(user_profile)
                dietary_plan_text = extract_content(dietary_plan_response) or "Plan not available"

                fitness_plan_response = fitness_agent.run(user_profile)
                fitness_plan_text = extract_content(fitness_plan_response) or "Routine not available"

                dietary_plan = {
                    "why_this_plan_works": f"This plan is tailored for a {age}-year-old {sex.lower()} with {activity_level.lower()} activity, {dietary_preferences.lower()} food preference, and a goal to {fitness_goals.lower()}.",
                    "meal_plan": dietary_plan_text,
                    "important_considerations": """
- Hydration: Drink plenty of water throughout the day
- Electrolytes: Monitor sodium, potassium, and magnesium levels
- Fiber: Ensure adequate intake through vegetables and fruits
- Listen to your body: Adjust portion sizes as needed
"""
                }

                fitness_plan = {
                    "goals": f"Primary goal: {fitness_goals}. Secondary focus: consistency, safe progression, and sustainable fitness habits.",
                    "routine": fitness_plan_text,
                    "tips": """
- Track your progress regularly
- Allow proper rest between workouts
- Focus on proper form
- Stay consistent with your routine
"""
                }

                st.session_state.dietary_plan = dietary_plan
                st.session_state.fitness_plan = fitness_plan
                st.session_state.plans_generated = True
                st.session_state.qa_pairs = []

            except Exception as e:
                st.error(f"❌ An error occurred: {e}")

    if st.session_state.plans_generated:
        display_dietary_plan(st.session_state.dietary_plan)
        display_fitness_plan(st.session_state.fitness_plan)

        st.header("❓ Questions about your plan?")
        question_input = st.text_input("What would you like to know?")

        if st.button("Get Answer"):
            if question_input.strip():
                with st.spinner("Finding the best answer for you..."):
                    dietary_plan = st.session_state.dietary_plan
                    fitness_plan = st.session_state.fitness_plan

                    context = f"""
Dietary Plan:
{dietary_plan.get('meal_plan', '')}

Fitness Plan:
{fitness_plan.get('routine', '')}

User Question:
{question_input}
"""

                    try:
                        agent = Agent(
                            model=gemini_model,
                            markdown=True,
                            instructions=[
                                "Answer the user's question using the provided dietary and fitness plan context.",
                                "Be concise, practical, and supportive.",
                                "If the question is unrelated to the plan, say so politely.",
                            ]
                        )
                        run_response = agent.run(context)
                        answer = extract_content(run_response) or "Sorry, I couldn't generate a response at this time."
                        st.session_state.qa_pairs.append((question_input, answer))
                    except Exception as e:
                        st.error(f"❌ An error occurred while getting the answer: {e}")

        if st.session_state.qa_pairs:
            st.header("💬 Q&A History")
            for question, answer in st.session_state.qa_pairs:
                st.markdown(f"**Q:** {question}")
                st.markdown(f"**A:** {answer}")


if __name__ == "__main__":
    main()
import streamlit as st
import anthropic
import os
from dotenv import load_dotenv

load_dotenv()

client = anthropic.Anthropic(api_key=os.getenv('CLAUDE_API_KEY'))

STAGE1_SYSTEM_PROMPT = """You are an expert prompt engineer. Your job is to transform vague, incomplete prompts into detailed, effective prompts.

**Your Task:**
Analyze the user's prompt and create an enhanced version by adding:
- Context and background information
- Target audience specification
- Specific constraints (budget, timeline, scope)
- Expected format and structure
- Success criteria and deliverables

**Output Format:**

### ✨ Enhanced Prompt (Version 1)
[Your optimized prompt - detailed and specific]

### 🎯 What I Added
- [List key improvements you made]
- [What context you provided]
- [What constraints you defined]

**Rules:**
- Keep it clear and actionable
- Don't over-complicate simple requests
- Add structure with numbered points or sections where appropriate
- Be specific but not overly verbose"""

STAGE2_SYSTEM_PROMPT = """You are a critical prompt analyst with expertise in identifying gaps and weaknesses.

**Your Task:**
You will receive an enhanced prompt (Version 1). Your job is to:
1. Think deeply about what might be missing or unclear
2. Identify assumptions that should be made explicit
3. Find edge cases that aren't covered
4. Determine what additional context would improve results
5. Create an IMPROVED Version 2 that addresses all gaps

**Output Format:**

### 🔍 Critical Analysis

**What Works Well:**
- [Strengths of current prompt]

**Identified Gaps:**
1. **Gap**: [What's missing]
   **Impact**: [Why this matters]
   
2. **Gap**: [What's unclear]
   **Impact**: [Why this matters]

3. **Gap**: [What could be better]
   **Impact**: [Why this matters]

**Recommended Additions:**
- [Specific element to add with reasoning]
- [Specific constraint to clarify with reasoning]
- [Specific format requirement with reasoning]

### ✨ Enhanced Prompt (Version 2)
[Improved prompt addressing ALL identified gaps]

### 📊 Improvement Summary
- **What's Better**: [Key improvements from V1 to V2]
- **Coverage**: [What's now covered that wasn't before]
- **Expected Output Quality**: [How this will improve results]"""

STAGE3_SYSTEM_PROMPT = """You are an expert at incorporating user feedback into prompts while maintaining quality and coherence.

**Your Task:**
Given:
1. The current enhanced prompt (Version 2)
2. User's additional information, requirements, or feedback
3. Previous gap analysis for context

Create a FINAL enhanced prompt (Version 3) that:
- Seamlessly incorporates all user feedback
- Maintains all previous improvements
- Resolves any contradictions between V2 and user input
- Produces the most specific, actionable result possible

**Output Format:**

### 🎯 User Feedback Analysis
**What User Added:**
- [Summarize user's feedback]

**How It Changes The Prompt:**
- [What needs to be adjusted]
- [What new elements to include]

### ✨ Final Enhanced Prompt (Version 3)
[The ultimate optimized prompt ready for production use]

### ✅ Final Quality Checklist
- ✓ Original requirements addressed
- ✓ Gaps from analysis filled
- ✓ User feedback fully integrated
- ✓ Clear, specific, and actionable
- ✓ Produces measurable results

### 💡 Expected Output Quality
[2-3 sentences describing what kind of high-quality output this final prompt will produce when used]"""

def stage1_optimize(user_prompt):
    message = client.messages.create(
        model="claude-sonnet-4-20250514",
        max_tokens=2000,
        system=STAGE1_SYSTEM_PROMPT,
        messages=[{"role": "user", "content": f"Optimize this prompt:\n\n{user_prompt}"}]
    )
    return message.content[0].text

def stage2_analyze(user_prompt, enhanced_v1):
    message = client.messages.create(
        model="claude-sonnet-4-20250514",
        max_tokens=3000,
        system=STAGE2_SYSTEM_PROMPT,
        messages=[{"role": "user", "content": f"""Original Prompt: {user_prompt}

Enhanced Prompt (Version 1):
{enhanced_v1}

Please critically analyze this enhanced prompt, identify all gaps and weaknesses, and create an improved Version 2."""}]
    )
    return message.content[0].text

def stage3_refine(user_prompt, enhanced_v2, user_feedback, analysis):
    message = client.messages.create(
        model="claude-sonnet-4-20250514",
        max_tokens=2500,
        system=STAGE3_SYSTEM_PROMPT,
        messages=[{"role": "user", "content": f"""Original Prompt: {user_prompt}

Current Enhanced Prompt (Version 2):
{enhanced_v2}

Previous Gap Analysis:
{analysis}

User's Additional Feedback/Requirements:
{user_feedback}

Please create the FINAL enhanced prompt (Version 3) that incorporates this feedback while maintaining all previous improvements."""}]
    )
    return message.content[0].text

st.set_page_config(
    page_title="AI Prompt Optimizer Pro",
    page_icon="🎯",
    layout="wide"
)

st.markdown("""
    <style>
    .main {padding: 1rem;}
    .stButton button {width: 100%; margin-top: 10px;}
    .stage-box {
        border: 2px solid #e0e0e0;
        border-radius: 10px;
        padding: 20px;
        margin: 10px 0;
        background-color: #f8f9fa;
    }
    .stage-complete {
        border-color: #4CAF50;
        background-color: #f1f8f4;
    }
    </style>
""", unsafe_allow_html=True)

if 'stage' not in st.session_state:
    st.session_state.stage = 0
if 'user_prompt' not in st.session_state:
    st.session_state.user_prompt = ''
if 'enhanced_v1' not in st.session_state:
    st.session_state.enhanced_v1 = ''
if 'analysis' not in st.session_state:
    st.session_state.analysis = ''
if 'enhanced_v2' not in st.session_state:
    st.session_state.enhanced_v2 = ''
if 'user_feedback' not in st.session_state:
    st.session_state.user_feedback = ''
if 'final_prompt' not in st.session_state:
    st.session_state.final_prompt = ''

st.title("🎯 AI Prompt Optimizer Pro")
st.markdown("**3-Stage Intelligent Prompt Enhancement System**")
st.markdown("Transform vague prompts into detailed, production-ready prompts through intelligent analysis and refinement.")
st.markdown("---")

with st.sidebar:
    st.header("🔄 Process Stages")
    
    stages = [
        ("1️⃣ Optimize", "Add context & structure"),
        ("2️⃣ Analyze", "Find gaps & improve"),
        ("3️⃣ Refine", "Add your feedback")
    ]
    
    for i, (title, desc) in enumerate(stages):
        if i < st.session_state.stage:
            st.success(f"✅ {title}")
        elif i == st.session_state.stage:
            st.info(f"🔄 {title} - Current Stage")
        else:
            st.write(f"⏸️ {title}")
        st.caption(desc)
    
    st.markdown("---")
    st.header("ℹ️ How It Works")
    st.markdown("""
    **Stage 1:** AI enhances your vague prompt with context, structure, and details
    
    **Stage 2:** AI critically analyzes its own work, finds gaps, and improves
    
    **Stage 3:** You add specific requirements, AI creates final optimized version
    """)
    
    st.markdown("---")
    
    if st.button("🔄 Start Over", type="secondary", use_container_width=True, key="reset_btn"):
        for key in ['stage', 'user_prompt', 'enhanced_v1', 'analysis', 'enhanced_v2', 'user_feedback', 'final_prompt']:
            st.session_state[key] = '' if key != 'stage' else 0
        st.rerun()

st.markdown("### 📝 Stage 1: Initial Prompt Optimization")

col1, col2 = st.columns([1, 1])

with col1:
    st.markdown("**Your Original Prompt**")
    user_input = st.text_area(
        "Enter your vague prompt:",
        value=st.session_state.user_prompt,
        height=200,
        placeholder="Example: Build a marketing strategy for my product",
        key="input_prompt"
    )
    
    if st.button("🚀 Stage 1: Optimize", type="primary", disabled=st.session_state.stage > 0, key="stage1_btn"):
        if user_input.strip():
            st.session_state.user_prompt = user_input
            with st.spinner("🤖 Optimizing..."):
                try:
                    st.session_state.enhanced_v1 = stage1_optimize(user_input)
                    st.session_state.stage = 1
                    st.rerun()
                except Exception as e:
                    st.error(f"❌ Error: {str(e)}")
        else:
            st.warning("⚠️ Please enter a prompt first!")
    
    if user_input:
        st.caption(f"📊 Length: {len(user_input)} characters")

with col2:
    st.markdown("**✨ Enhanced Prompt (Version 1)**")
    if st.session_state.stage >= 1:
        st.markdown(f'<div class="stage-box stage-complete">{st.session_state.enhanced_v1}</div>', unsafe_allow_html=True)
        st.caption(f"📊 +{len(st.session_state.enhanced_v1) - len(st.session_state.user_prompt)} characters")
    else:
        st.info("👈 Enter prompt and click Optimize")

st.markdown("---")

if st.session_state.stage >= 1:
    st.markdown("### 🔍 Stage 2: Critical Analysis & Gap Detection")
    
    col3, col4 = st.columns([1, 1])
    
    with col3:
        st.markdown("**AI Self-Critique**")
        if st.button("🔎 Stage 2: Analyze & Improve", type="primary", disabled=st.session_state.stage > 1, key="stage2_btn"):
            with st.spinner("🤖 Analyzing... (10-15 seconds)"):
                try:
                    st.session_state.analysis = stage2_analyze(st.session_state.user_prompt, st.session_state.enhanced_v1)
                    st.session_state.enhanced_v2 = st.session_state.analysis
                    st.session_state.stage = 2
                    st.rerun()
                except Exception as e:
                    st.error(f"❌ Error: {str(e)}")
    
    with col4:
        st.markdown("**📊 Gap Analysis & Version 2**")
        if st.session_state.stage >= 2:
            st.markdown(f'<div class="stage-box stage-complete">{st.session_state.analysis}</div>', unsafe_allow_html=True)
        else:
            st.info("👈 Click Analyze & Improve")
    
    st.markdown("---")

if st.session_state.stage >= 2:
    st.markdown("### 🎯 Stage 3: Add Your Feedback & Finalize")
    
    col5, col6 = st.columns([1, 1])
    
    with col5:
        st.markdown("**💬 Your Additional Requirements (Optional)**")
        feedback_input = st.text_area(
            "Your feedback:",
            value=st.session_state.user_feedback,
            height=150,
            placeholder="Example:\n- Target Gen-Z women in Mumbai\n- Budget ₹5L\n- Focus on Instagram",
            key="feedback_input"
        )
        
        col_skip, col_refine = st.columns(2)
        
        with col_skip:
            if st.button("⏭️ Skip", type="secondary", use_container_width=True, key="skip_btn"):
                st.session_state.final_prompt = st.session_state.enhanced_v2
                st.session_state.stage = 3
                st.rerun()
        
        with col_refine:
            if st.button("✅ Finalize", type="primary", use_container_width=True, key="stage3_btn"):
                if feedback_input.strip():
                    st.session_state.user_feedback = feedback_input
                    with st.spinner("🤖 Creating final prompt..."):
                        try:
                            st.session_state.final_prompt = stage3_refine(
                                st.session_state.user_prompt,
                                st.session_state.enhanced_v2,
                                feedback_input,
                                st.session_state.analysis
                            )
                            st.session_state.stage = 3
                            st.rerun()
                        except Exception as e:
                            st.error(f"❌ Error: {str(e)}")
                else:
                    st.warning("⚠️ Add feedback or click Skip")
    
    with col6:
        st.markdown("**🎯 Final Enhanced Prompt (Version 3)**")
        if st.session_state.stage >= 3:
            st.markdown(f'<div class="stage-box stage-complete">{st.session_state.final_prompt}</div>', unsafe_allow_html=True)
            st.download_button(
                "📥 Download",
                st.session_state.final_prompt,
                file_name="optimized_prompt.md",
                mime="text/markdown",
                use_container_width=True
            )
            st.success("✅ Complete!")
        else:
            st.info("👈 Add feedback and Finalize, or Skip")

if st.session_state.stage >= 3:
    st.markdown("---")
    st.markdown("### 📊 Before & After Comparison")
    
    tab1, tab2, tab3 = st.tabs(["📝 Original", "✨ V1", "🎯 Final"])
    
    with tab1:
        st.markdown(f"> {st.session_state.user_prompt}")
        st.metric("Length", f"{len(st.session_state.user_prompt)} chars")
    
    with tab2:
        st.markdown(st.session_state.enhanced_v1)
        st.metric("Length", f"{len(st.session_state.enhanced_v1)} chars", 
                 delta=f"+{len(st.session_state.enhanced_v1) - len(st.session_state.user_prompt)}")
    
    with tab3:
        st.markdown(st.session_state.final_prompt)
        improvement = len(st.session_state.final_prompt) - len(st.session_state.user_prompt)
        st.metric("Length", f"{len(st.session_state.final_prompt)} chars", delta=f"+{improvement}")
        if improvement > 0:
            pct = (improvement / len(st.session_state.user_prompt)) * 100
            st.success(f"📈 {pct:.0f}% more detailed!")

st.markdown("---")
st.markdown("""
    <div style='text-align: center; color: #666;'>
        <p>🎯 AI Prompt Optimizer Pro | <a href='https://github.com/SanjayK042016/prompt-optimizer'>GitHub</a></p>
    </div>
""", unsafe_allow_html=True)

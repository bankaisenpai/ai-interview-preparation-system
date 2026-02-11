import streamlit as st
import pandas as pd
from datetime import datetime

# ========================================
# PAGE CONFIGURATION
# ========================================
st.set_page_config(
    page_title="AI Interview Prep System",
    page_icon="🎤",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ========================================
# CUSTOM CSS (Make it look professional)
# ========================================
st.markdown("""
    <style>
    .main-header {
        font-size: 3rem;
        font-weight: bold;
        text-align: center;
        color: #1E88E5;
        margin-bottom: 0;
    }
    .sub-header {
        text-align: center;
        color: #757575;
        font-size: 1.2rem;
        margin-bottom: 2rem;
    }
    .feature-box {
        background-color: #f0f2f6;
        padding: 20px;
        border-radius: 10px;
        margin: 10px 0;
    }
    .stButton>button {
        background-color: #1E88E5;
        color: white;
        font-size: 1.1rem;
        border-radius: 8px;
        padding: 0.5rem 2rem;
    }
    </style>
""", unsafe_allow_html=True)

# ========================================
# SIDEBAR NAVIGATION
# ========================================
st.sidebar.title("🎯 Navigation")
page = st.sidebar.radio(
    "Go to",
    ["🏠 Home", "📄 Upload Resume", "🎤 Start Interview", "📊 View Results"]
)

# Role selection in sidebar
st.sidebar.markdown("---")
st.sidebar.subheader("Select Target Role")
job_role = st.sidebar.selectbox(
    "Choose your role:",
    ["Data Scientist", "ML Engineer", "Data Analyst", "AI Researcher", "Backend Developer","Frontend Developer","cyber Security","Full Stack Developer", "DevOps Engineer", "Cloud Engineer", "Software Engineer"]
)

# Difficulty level
difficulty = st.sidebar.select_slider(
    "Difficulty Level:",
    options=["Beginner", "Intermediate", "Advanced", "FAANG"]
)

st.sidebar.markdown("---")
st.sidebar.info("💡 **Tip**: Upload your resume first to get personalized questions!")

# ========================================
# PAGE 1: HOME
# ========================================
if page == "🏠 Home":
    st.markdown("<h1 class='main-header'>🎤 AI Interview Preparation System</h1>", unsafe_allow_html=True)
    st.markdown("<p class='sub-header'>Ace your next tech interview with AI-powered practice</p>", unsafe_allow_html=True)
    
    # Introduction
    col1, col2, col3 = st.columns(3)
    
    with col1:
        st.markdown("<div class='feature-box'>", unsafe_allow_html=True)
        st.markdown("### 📄 Resume Analysis")
        st.write("Upload your resume and get tailored questions based on your skills and experience.")
        st.markdown("</div>", unsafe_allow_html=True)
    
    with col2:
        st.markdown("<div class='feature-box'>", unsafe_allow_html=True)
        st.markdown("### 🎙️ Voice Analysis")
        st.write("Answer questions using your voice. Get real-time feedback on clarity and content.")
        st.markdown("</div>", unsafe_allow_html=True)
    
    with col3:
        st.markdown("<div class='feature-box'>", unsafe_allow_html=True)
        st.markdown("### 🤖 3D AI Interviewer")
        st.write("Interact with a realistic 3D avatar that asks questions and responds to your answers.")
        st.markdown("</div>", unsafe_allow_html=True)
    
    st.markdown("---")
    
    # Quick stats (placeholder)
    st.subheader("📈 Your Progress")
    col1, col2, col3, col4 = st.columns(4)
    col1.metric("Interviews Completed", "0", "0")
    col2.metric("Average Score", "0%", "0%")
    col3.metric("Questions Answered", "0", "0")
    col4.metric("Improvement Rate", "0%", "0%")
    
    st.markdown("---")
    
    # Call to action
    st.success("👉 **Ready to start?** Upload your resume in the sidebar and begin your interview prep!")
    
    if st.button("🚀 Get Started Now", use_container_width=True):
        st.balloons()
        st.info("Navigate to '📄 Upload Resume' from the sidebar to begin!")

# ========================================
# PAGE 2: UPLOAD RESUME
# ========================================
elif page == "📄 Upload Resume":
    st.title("📄 Upload Your Resume")
    st.markdown("Upload your resume (PDF format) to generate personalized interview questions.")
    
    # File uploader
    uploaded_file = st.file_uploader(
        "Choose your resume (PDF only)",
        type=['pdf'],
        help="Upload your latest resume in PDF format"
    )
    
    if uploaded_file is not None:
        col1, col2 = st.columns([2, 1])
        
        with col1:
            st.success(f"✅ File uploaded: **{uploaded_file.name}**")
            st.info(f"📦 File size: {uploaded_file.size / 1024:.2f} KB")
            
            # Placeholder for resume preview
            st.markdown("### 📋 Resume Preview")
            st.warning("🚧 Resume parsing will be implemented in the next step!")
            
            # Simulate extracted info (placeholder)
            with st.expander("🔍 Extracted Information (Coming Soon)"):
                st.write("- **Skills**: Python, Machine Learning, SQL, Azure")
                st.write("- **Experience**: 1 year")
                st.write("- **Projects**: 3 detected")
        
        with col2:
            st.markdown("### ⚙️ Options")
            
            # Generate questions button
            if st.button("🎯 Generate Questions", use_container_width=True):
                with st.spinner("Analyzing your resume..."):
                    import time
                    time.sleep(2)  # Simulate processing
                    st.success("✅ 8 questions generated!")
                    st.info("Navigate to '🎤 Start Interview' to begin!")
            
            # Clear button
            if st.button("🗑️ Clear Resume", use_container_width=True):
                st.rerun()
    
    else:
        st.info("👆 Please upload your resume to continue")
        
        # Sample resume format guide
        with st.expander("📝 Resume Format Tips"):
            st.markdown("""
            **For best results, ensure your resume includes:**
            - Clear section headings (Skills, Experience, Projects)
            - Bullet points for achievements
            - Technical skills section
            - Project descriptions with technologies used
            """)

# ========================================
# PAGE 3: START INTERVIEW
# ========================================
elif page == "🎤 Start Interview":
        st.title("🎤 AI Interview Simulation")
    
    # Interview settings
        col1, col2 = st.columns([3, 1])
    
        with col1:
            st.markdown(f"### 🎯 Role: {job_role} | Difficulty: {difficulty}")
    
        with col2:
        # Timer
            st.markdown("### ⏱️ Time")
            if 'start_time' not in st.session_state:
                st.session_state.start_time = datetime.now()
        
            elapsed = (datetime.now() - st.session_state.start_time).seconds
            mins, secs = divmod(elapsed, 60)
            st.markdown(f"**{mins:02d}:{secs:02d}**")
    
        st.markdown("---")
    
    # 3D Avatar Section
        st.subheader("🤖 Meet Your AI Interviewer")
    
    # Avatar control buttons
        col1, col2, col3, col4 = st.columns(4)
        with col1:
         avatar_mood = st.selectbox("Avatar Mood", ["Professional", "Friendly", "Serious"])
        with col2:
            show_subtitles = st.checkbox("Show Subtitles", value=True)
        with col3:
            avatar_voice = st.selectbox("Voice", ["Male", "Female", "Neutral"])
    
    # Load avatar HTML
        avatar_html = f"""
    <!DOCTYPE html>
    <html>
    <head>
        <style>
            body {{ margin: 0; overflow: hidden; background: linear-gradient(135deg, #667eea 0%, #764ba2 100%); }}
            #container {{ width: 100%; height: 600px; }}
            #info {{
                position: absolute;
                top: 10px;
                left: 10px;
                background: rgba(255,255,255,0.9);
                padding: 10px;
                border-radius: 5px;
                font-family: Arial;
            }}
        </style>
    </head>
    <body>
        <div id="info">
            <strong>👤 Interviewer Ready</strong><br>
            Mood: {avatar_mood}<br>
            Voice: {avatar_voice}
        </div>
        <div id="container"></div>

        <script src="https://cdnjs.cloudflare.com/ajax/libs/three.js/r128/three.min.js"></script>
        <script src="https://cdn.jsdelivr.net/npm/three@0.128.0/examples/js/loaders/GLTFLoader.js"></script>
        <script src="https://cdn.jsdelivr.net/npm/three@0.128.0/examples/js/controls/OrbitControls.js"></script>

        <script>
            let scene, camera, renderer, avatar;

            function init() {{
                scene = new THREE.Scene();
                scene.background = new THREE.Color(0x667eea);
                scene.fog = new THREE.Fog(0x667eea, 5, 15);

                camera = new THREE.PerspectiveCamera(45, window.innerWidth / 600, 0.1, 1000);
                camera.position.set(0, 1.7, 2.5);

                renderer = new THREE.WebGLRenderer({{ antialias: true, alpha: true }});
                renderer.setSize(window.innerWidth, 600);
                renderer.shadowMap.enabled = true;
                renderer.shadowMap.type = THREE.PCFSoftShadowMap;
                document.getElementById('container').appendChild(renderer.domElement);

                // Lighting
                const ambientLight = new THREE.AmbientLight(0xffffff, 0.5);
                scene.add(ambientLight);

                const keyLight = new THREE.DirectionalLight(0xffffff, 0.8);
                keyLight.position.set(5, 10, 7.5);
                keyLight.castShadow = true;
                keyLight.shadow.mapSize.width = 2048;
                keyLight.shadow.mapSize.height = 2048;
                scene.add(keyLight);

                const fillLight = new THREE.DirectionalLight(0x9090ff, 0.3);
                fillLight.position.set(-5, 5, -5);
                scene.add(fillLight);

                const backLight = new THREE.DirectionalLight(0xffffff, 0.4);
                backLight.position.set(0, 5, -10);
                scene.add(backLight);

                // Ground
                const groundGeo = new THREE.PlaneGeometry(20, 20);
                const groundMat = new THREE.ShadowMaterial({{ opacity: 0.3 }});
                const ground = new THREE.Mesh(groundGeo, groundMat);
                ground.rotation.x = -Math.PI / 2;
                ground.receiveShadow = true;
                scene.add(ground);

                // Controls
                const controls = new THREE.OrbitControls(camera, renderer.domElement);
                controls.target.set(0, 1.5, 0);
                controls.enableDamping = true;
                controls.dampingFactor = 0.05;
                controls.minDistance = 1.5;
                controls.maxDistance = 4;
                controls.maxPolarAngle = Math.PI / 2;
                controls.enablePan = false;

                // Load avatar
                loadAvatar();

                animate();
            }}

            function loadAvatar() {{
                const loader = new THREE.GLTFLoader();
                
                // Use Ready Player Me avatar
                const avatarURL = 'https://models.readyplayer.me/64bfa15f0e72c63d7c3934a6.glb';
                
                loader.load(
                    avatarURL,
                    function(gltf) {{
                        avatar = gltf.scene;
                        avatar.position.set(0, 0, 0);
                        
                        avatar.traverse((node) => {{
                            if (node.isMesh) {{
                                node.castShadow = true;
                                node.receiveShadow = true;
                            }}
                        }});

                        scene.add(avatar);
                        
                        // Breathing animation
                        breathingAnimation();
                    }},
                    undefined,
                    function(error) {{
                        console.error('Error:', error);
                        createSimpleAvatar();
                    }}
                );
            }}

            function createSimpleAvatar() {{
                // Professional looking fallback
                const group = new THREE.Group();

                // Head
                const headGeo = new THREE.SphereGeometry(0.15, 32, 32);
                const skinMat = new THREE.MeshStandardMaterial({{ 
                    color: 0xffdbac,
                    roughness: 0.7,
                    metalness: 0.1
                }});
                const head = new THREE.Mesh(headGeo, skinMat);
                head.position.y = 1.7;
                head.castShadow = true;
                group.add(head);

                // Business suit body
                const bodyGeo = new THREE.CylinderGeometry(0.15, 0.18, 0.6, 32);
                const suitMat = new THREE.MeshStandardMaterial({{ 
                    color: 0x2c3e50,
                    roughness: 0.5
                }});
                const body = new THREE.Mesh(bodyGeo, suitMat);
                body.position.y = 1.2;
                body.castShadow = true;
                group.add(body);

                avatar = group;
                scene.add(avatar);
                breathingAnimation();
            }}

            function breathingAnimation() {{
                let time = 0;
                setInterval(() => {{
                    time += 0.02;
                    if (avatar) {{
                        avatar.position.y = Math.sin(time) * 0.01;
                    }}
                }}, 30);
            }}

            function animate() {{
                requestAnimationFrame(animate);
                renderer.render(scene, camera);
            }}

            init();
        </script>
    </body>
    </html>
    """
    
        st.components.v1.html(avatar_html, height=620, scrolling=False)
    
    # Rest of your interview code...
        
        # Question display
        st.subheader("❓ Question 1 of 8")
        st.markdown("""
        <div class='feature-box'>
        <h3>Can you explain the difference between supervised and unsupervised learning?</h3>
        <p style='color: #757575;'>Category: Machine Learning Fundamentals</p>
        </div>
        """, unsafe_allow_html=True)
        
        # Answer input section
        st.markdown("### 🎙️ Your Answer")
        
        tab1, tab2 = st.tabs(["🎤 Voice Input", "⌨️ Text Input"])
        
        with tab1:
            st.info("🚧 Voice recording will be implemented using Whisper!")
            col1, col2, col3 = st.columns([1, 1, 1])
            with col1:
                if st.button("🔴 Start Recording", use_container_width=True):
                    st.warning("Recording feature coming soon!")
            with col2:
                st.button("⏸️ Pause", use_container_width=True, disabled=True)
            with col3:
                st.button("⏹️ Stop", use_container_width=True, disabled=True)
        
        with tab2:
            answer = st.text_area(
                "Type your answer here:",
                height=150,
                placeholder="Start typing your answer..."
            )
            
            if st.button("📤 Submit Answer", use_container_width=True):
                if answer:
                    st.success("✅ Answer submitted!")
                    st.balloons()
                else:
                    st.error("Please provide an answer!")
        
        st.markdown("---")
        
        # Navigation buttons
        col1, col2, col3 = st.columns([1, 2, 1])
        with col1:
            st.button("⏮️ Previous Question", disabled=True)
        with col3:
            st.button("Next Question ⏭️")

# ========================================
# PAGE 4: VIEW RESULTS
# ========================================
elif page == "📊 View Results":
    st.title("📊 Interview Results & Feedback")
    
    # Overall score
    st.markdown("### 🎯 Overall Performance")
    col1, col2, col3 = st.columns(3)
    
    with col1:
        st.metric("Overall Score", "0%", "0%", delta_color="normal")
    with col2:
        st.metric("Questions Answered", "0/8", "0")
    with col3:
        st.metric("Average Time/Question", "0 min", "0")
    
    st.markdown("---")
    
    # Detailed feedback (placeholder)
    st.subheader("📝 Detailed Feedback")
    st.info("🚧 Complete an interview to see detailed feedback here!")
    
    # Sample feedback structure
    with st.expander("Preview: Feedback Format"):
        st.markdown("""
        **Question 1**: Explain supervised learning
        - **Your Score**: 85/100
        - **Strengths**: Clear explanation, good examples
        - **Improvements**: Could mention more algorithms
        - **Suggested Answer**: [AI-generated ideal answer]
        """)
    
    st.markdown("---")
    
    # Download report button
    if st.button("📥 Download Full Report (PDF)", use_container_width=True):
        st.warning("Report generation coming soon!")
    
    # Retry button
    if st.button("🔄 Start New Interview", use_container_width=True):
        st.info("Navigate to 'Upload Resume' to start fresh!")

# ========================================
# FOOTER
# ========================================
st.markdown("---")
st.markdown("""
<div style='text-align: center; color: #757575;'>
    <p>Built with ❤️ by [Your Name] | BCA 3rd Year Project | 
    <a href='https://github.com/yourusername' target='_blank'>GitHub</a> | 
    <a href='https://linkedin.com/in/yourprofile' target='_blank'>LinkedIn</a>
    </p>
</div>
""", unsafe_allow_html=True)
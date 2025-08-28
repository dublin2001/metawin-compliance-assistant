import streamlit as st
import google.generativeai as genai
import json
import re
from datetime import datetime

# --- VERSION INFO ---
APP_VERSION = "v2.1.0"
LAST_UPDATED = "2025-08-28"
FEATURES = [
    "✅ Persistent case view (no accidental closing on copy)",
    "✅ Special insult handling (warning instead of escalation)", 
    "✅ C-Level escalation references",
    "✅ Embedded Metawin policies",
    "✅ Self-exclusion support with help resources",
    "✅ Additional context input field"
]

# --- Page Configuration ---
st.set_page_config(
    page_title="Metawin Compliance Assistant",
    page_icon="🛡️",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# --- Custom CSS for better styling ---
st.markdown("""
<style>
    .main-header {
        text-align: center;
        color: #1f77b4;
        margin-bottom: 2rem;
    }
    .severity-critical {
        background: linear-gradient(90deg, #ff4444, #ff6666);
        color: white;
        padding: 0.5rem 1rem;
        border-radius: 0.5rem;
        font-weight: bold;
        text-align: center;
    }
    .severity-high {
        background: linear-gradient(90deg, #ff8800, #ffaa44);
        color: white;
        padding: 0.5rem 1rem;
        border-radius: 0.5rem;
        font-weight: bold;
        text-align: center;
    }
    .severity-medium {
        background: linear-gradient(90deg, #ffbb33, #ffcc66);
        color: white;
        padding: 0.5rem 1rem;
        border-radius: 0.5rem;
        font-weight: bold;
        text-align: center;
    }
    .severity-low {
        background: linear-gradient(90deg, #44bb44, #66cc66);
        color: white;
        padding: 0.5rem 1rem;
        border-radius: 0.5rem;
        font-weight: bold;
        text-align: center;
    }
    .response-box {
        background-color: #f8f9fa;
        border: 1px solid #dee2e6;
        border-radius: 0.5rem;
        padding: 1rem;
        margin: 0.5rem 0;
    }
    .guidance-box {
        background-color: #e7f3ff;
        border-left: 4px solid #1f77b4;
        padding: 1rem;
        margin: 0.5rem 0;
        border-radius: 0 0.5rem 0.5rem 0;
    }
    .escalation-box {
        background-color: #fff3cd;
        border-left: 4px solid #ffc107;
        padding: 1rem;
        margin: 0.5rem 0;
        border-radius: 0 0.5rem 0.5rem 0;
    }
</style>
""", unsafe_allow_html=True)



# --- Title and Description ---
st.markdown('<h1 class="main-header">🛡️ METAWIN Compliance tips and Assistant for Customer Service</h1>', unsafe_allow_html=True)

# --- VERSION DISPLAY ---
st.markdown(f"""
<div style="text-align: center; background: linear-gradient(90deg, #e3f2fd, #f0f8ff); 
     padding: 10px; border-radius: 8px; margin: 10px 0; border: 1px solid #2196f3;">
    <strong>📱 Version {APP_VERSION}</strong> | 
    <span style="color: #666;">Last Updated: {LAST_UPDATED}</span> | 
    <span style="color: #1f77b4;">👨‍💻 Developed by Rafael Gomez</span> | 
    <span style="color: #28a745;">✅ Latest Features Active</span>
</div>
""", unsafe_allow_html=True)

st.markdown("""
<div style="text-align: center; margin-bottom: 2rem; color: #666;">
    <p style="font-size: 1.1rem; line-height: 1.6;">
        This tool leverages AI (Google Gemini 2.0 Flash) to analyze customer communications,<br>
        assess their severity, and provide standardized guidance for the Customer Service team,<br>
        in line with <strong>Metawin.com</strong>'s policies.
    </p>
</div>
""", unsafe_allow_html=True)

# --- Gemini API Configuration ---
try:
    genai.configure(api_key=st.secrets["GOOGLE_API_KEY"])
    model = genai.GenerativeModel('gemini-2.0-flash')
    st.success("✅ AI Model successfully configured")
except Exception as e:
    st.error("❌ Error configuring the Google API. Ensure your GOOGLE_API_KEY is set in Streamlit's secrets.")
    st.stop()

# --- Metawin Official Terms and Conditions (Embedded) ---
METAWIN_TERMS_CONDITIONS = """
METAWIN.COM OFFICIAL TERMS AND CONDITIONS
========================================

=== WITHDRAWAL POLICY (Section 8) ===
- Swaps out of MetaWin balance made to associated crypto wallet
- Additional verification procedures may be required for outbound swaps
- Additional 0.005 ETH fee to cover transactional gas
- Maximum limit of 5 ETH per 24 hours period
- All custodial deposits must be wagered at least once (1x) before withdrawal
- Users with closed/suspended accounts must open Discord ticket for fund recovery

=== VERIFICATION REQUIREMENTS (Section 10) ===
- Level 1: Email verification (required for deposits)
- Level 2: Phone verification (required for withdrawals) 
- Level 3: ID verification (required for withdrawals >$2,000)
- Level 4: Enhanced verification (VIP accounts, large transactions)
- External verification checks with third party agencies may be conducted
- Account restrictions until verification completed to satisfaction
- 7 days to provide requested documents or account deactivated

=== ACCOUNT MANAGEMENT (Section 4) ===
- One customer account per wallet address allowed
- Registration details must always be kept up to date
- Contact Customer Support via Discord-Arena to update details
- Name at registration must match government issued ID
- Account transfers between users prohibited
- Inactive accounts (12+ months no login) may be deactivated with balance zeroed

=== DISPUTE RESOLUTION (Section 18) ===
- Initial Resolution: Contact Customer Support via Discord-Arena with "complaint" in ticket
- Must include: username, full name, detailed explanation, specific dates/times
- Response within 5 calendar days (up to 10 days if complex)
- Operations Team Escalation: If unsatisfied with initial response
- Senior Management Escalation: Final internal escalation level
- External mediation available if internal resolution fails

=== WAGERING REQUIREMENTS (Section 5) ===
- All custodial deposits must be wagered 1x before withdrawal
- Applies universally regardless of amount, currency, location, or VIP status
- Example: $100 deposit requires $100 in wagers before withdrawal eligibility
- Win/loss irrelevant - only that funds are played through once

=== MAXIMUM WIN LIMITS (Section 10.3) ===
- Maximum win on any single round/session: $2,000,000 USD
- Applies regardless of game type or wager value

=== FRAUDULENT CONDUCT (Section 11) ===
- Account suspension/deactivation for suspicious activity
- Money laundering monitoring on all transactions
- No reversal of purchases if account suspended for fraud
- Information sharing with authorities, banks, financial institutions
- Full cooperation required with MetaWin investigations

=== RESTRICTED REGIONS ===
- Absolute restrictions: Australia, Austria, Aruba, Bonaire, Curacao, Comoros, France, Germany, Netherlands, Spain, United Kingdom, USA, FATF Blacklisted countries
- Account suspension/termination for VPN use to circumvent restrictions
- Not eligible for prizes if participating from excluded jurisdiction

=== COMPLAINT PROCEDURES (Section 18) ===
- Must use Discord-Arena and open ticket
- Include "complaint" at beginning of "How can we help you?" section
- Use registered email address for privacy protection
- Required information: username, full name, detailed explanation, dates/times
- Investigation begins immediately upon receipt
- Written response with findings and conclusions provided

=== ACCOUNT SUSPENSION/TERMINATION (Section 19) ===
- Right to deactivate/suspend without notice for any reason
- Multiple accounts prohibited
- False/misleading information grounds for termination
- VPN/proxy use for location masking prohibited
- Under 18 years old prohibited
- System/bot use for unfair advantage prohibited
- Funds may be withheld for violations

=== SELF-EXCLUSION POLICY (Separate Document) ===
- Voluntary self-exclusion available by opening support ticket at Arena - Discord
- Two options: Permanent (indefinite, cannot be reversed) or Limited Timeout (selected period)
- Self-exclusion takes effect within 24 hours of request
- If platform still accessible after 24h, customer must inform immediately via Arena - Discord ticket
- During exclusion: no platform access, account history accessible only via Arena - Discord ticket
- Limited Timeout automatically reinstates access at conclusion
- No marketing materials during exclusion period
- MetaWin may exclude customers at sole discretion if gaming problem indicated
- Creating/accessing another account while self-excluded is prohibited (permanent ban risk)
- MetaWin not responsible for losses from circumventing self-exclusion program
- Losses during exclusion period not refunded
- Gambling Therapy Website recommended: www.gamblingtherapy.org
- Separate Self-Exclusion Policy document available

=== LICENSING AND REGULATION ===
- Owned by Asobi N.V., Abraham de Veerstraat 9, Willemstad, Curacao
- Licensed by Government of Autonomous Island of Anjouan, Union of Comoros
- License No. ALSI-1523 12009-FI3
- Company number 153109

=== COMMUNICATION PROTOCOLS ===
- Customer Support via Discord-Arena tickets only
- Email communications must use registered email address
- All communications may be recorded and retained
- Response times: 5 days standard, up to 10 days for complex issues
"""

# Set company_policies to official terms
company_policies = METAWIN_TERMS_CONDITIONS

# Display policy status
st.success("✅ Official Metawin.com Terms & Conditions are active and integrated")

# --- User Input Section ---
st.markdown("### 📝 Customer Communication Analysis")
st.markdown("Add both the customer's message and any relevant context information for a more accurate analysis.")

# Create two columns for input
col_input1, col_input2 = st.columns([3, 2])

with col_input1:
    st.markdown("**Customer Communication:**")
    customer_text = st.text_area(
        "Customer communication",
        height=200,
        placeholder="Example: 'I've been waiting for my withdrawal for 3 days and nobody is responding to my emails. This is unacceptable and I'm considering legal action...'",
        label_visibility="collapsed"
    )

with col_input2:
    st.markdown("**Additional Context (Optional):**")
    additional_context = st.text_area(
        "Additional context",
        height=200,
        placeholder="Add relevant information such as:\n• Player history (VIP status, deposits, etc.)\n• Previous tickets/interactions\n• Game activity (recent wins/losses)\n• Account status/verification level\n• Transaction history\n• Withdrawal patterns\n• Any other relevant data...",
        label_visibility="collapsed"
    )

# --- Analysis and Clear Buttons ---
col1, col2, col3 = st.columns([1, 1, 2])

with col1:
    if st.button("🧹 Clear All", help="Clear both fields"):
        st.session_state['clear_fields'] = True
        st.rerun()

with col3:
    analyze_button = st.button("🔍 Analyze Communication", type="primary", use_container_width=True)

# Clear fields if button was pressed
if st.session_state.get('clear_fields', False):
    customer_text = ""
    additional_context = ""
    st.session_state['clear_fields'] = False

# Check if analysis should be cleared (after showing results)
if st.session_state.get('clear_analysis', False):
    st.session_state['clear_analysis'] = False
    st.success("🔄 Ready for new analysis")
    st.stop()  # Stop execution to clear the displayed results

# Initialize session state for analysis data
if 'analysis_data' not in st.session_state:
    st.session_state['analysis_data'] = None
if 'analysis_available' not in st.session_state:
    st.session_state['analysis_available'] = False
if 'last_customer_text' not in st.session_state:
    st.session_state['last_customer_text'] = ""
if 'last_additional_context' not in st.session_state:
    st.session_state['last_additional_context'] = ""

if analyze_button:
    if customer_text.strip():
        with st.spinner("🤖 Analyzing with Gemini AI... Please wait."):
            # Store the analysis inputs in session state
            st.session_state['last_customer_text'] = customer_text
            st.session_state['last_additional_context'] = additional_context
            # --- Build the Prompt ---
            prompt = f"""
            You are an expert Compliance and Risk Management assistant for a crypto casino named "Metawin.com". Your mission is to analyze customer communications and provide clear, actionable guidance for the Customer Service (CS) team.

            IMPORTANT: You MUST base your responses on Metawin.com's actual policies provided below. Do NOT use generic industry standards when specific company policies are available.

            METAWIN.COM COMPANY POLICIES:
            {company_policies if company_policies else "No specific company policies provided. Use general industry standards as fallback."}

            Your responses must reference specific sections from these policies when applicable.
            
            IMPORTANT: The Self-Exclusion Policy is a SEPARATE document from the Terms and Conditions. Do NOT refer to it as "Section 4.7" - refer to it as "MetaWin Self-Exclusion Policy" or "our Self-Exclusion Policy document".

            SEVERITY ASSESSMENT CRITERIA:
            
            **Critical (Immediate Escalation):**
            - Legal threats or mentions of lawyers/litigation
            - Accusations of fraud, scam, or money laundering
            - Technical errors affecting withdrawals/deposits (business continuity risk)
            - Security breaches or account compromise reports
            - Regulatory threats or mentions of reporting to authorities
            - Threats of violence or aggressive behavior (NO customer response for physical threats)
            - Gambling addiction crisis requiring immediate intervention (ALWAYS provide supportive response)
            - Self-exclusion requests (permanent or limited timeout) (ALWAYS provide helpful response)
            - Circumvention of active self-exclusion measures
            - Actual violations requiring immediate action (not questions about rules)
            
            **High:**
            - Active withdrawal delays over 24-48 hours without resolution
            - Technical issues currently affecting gameplay or account access with money involved
            - Disputed transactions or bonus violations (actual disputes, not questions)
            - KYC/verification problems currently blocking access to funds
            - Multiple failed support attempts without resolution (pattern of frustration)
            - Complaints about unfair game outcomes with financial impact
            - INSULTS, ABUSIVE LANGUAGE, or DISRESPECTFUL BEHAVIOR (requires warning response, not escalation)
            
            **Medium:**
            - General complaints about service quality with moderate frustration
            - Minor technical glitches not affecting money but causing inconvenience
            - Complex questions about bonus terms or promotions requiring detailed explanation
            - Account verification requests with urgency
            - Gameplay inquiries requiring investigation
            
            **Low:**
            - Basic how-to questions
            - General information requests (including eligibility questions)
            - Simple policy clarifications (e.g., "Can I play from Spain?", "What are the withdrawal limits?")
            - Compliments or positive feedback
            - Simple account preference changes
            - Questions about terms and conditions without active issues
            - Informational queries about restricted regions, fees, limits, etc.
            - Preventive questions (asking before taking action)
            
            **IMPORTANT EXAMPLES:**
            - "Can I play from Spain?" = LOW (simple policy question, direct answer available)
            - "What are the withdrawal limits?" = LOW (informational query)
            - "My withdrawal has been pending for 3 days" = HIGH (active issue with money)
            - "I can't access my account with $5000 in it" = HIGH (money access blocked)
            - "You stole my money, I'm calling my lawyer" = CRITICAL (legal threat)
            - "How do I verify my account?" = LOW (preventive information)
            - "My verification was rejected and I need my money" = HIGH (active issue blocking funds)
            - "I want to self-exclude permanently" = CRITICAL (self-exclusion request → PROVIDE supportive response)
            - "How do I take a break from gambling?" = CRITICAL (gambling concern → PROVIDE supportive response)
            - "I'm going to hurt someone if you don't fix this" = CRITICAL (physical threat → NO customer response)
            - "What is self-exclusion?" = MEDIUM (information about responsible gaming)

            Analyze the following customer communication and return your analysis EXCLUSIVELY in JSON format, with no other text before or after the JSON object. The JSON must have the following keys:

            1.  "severity": A string with one of the following values: "Low", "Medium", "High", "Critical (Immediate Escalation)".
            2.  "severity_explanation": A concise explanation for why you assigned this severity level, referencing the specific criteria above.
            3.  "agent_guidance": Clear and direct instructions for the CS agent. It should include:
                - A summary of the issue
                - The immediate action to be taken (e.g., respond, do not respond, escalate)
                - A reference to relevant Metawin.com policies (e.g., "Terms and Conditions regarding withdrawals", "Responsible Gaming Policy")
                - Timeline for resolution if applicable
            4.  "customer_response": A proposed response to the customer. It must be professional, empathetic yet firm, upholding the company's policies without being aggressive. ALWAYS include a reference to the official Terms and Conditions with this exact link: https://metawin.com/terms-and-conditions/ when relevant to the customer's inquiry. 
            
            SPECIAL CASE - GAMBLING PROBLEMS/SELF-EXCLUSION: For issues related to gambling problems or self-exclusion requests, ALWAYS provide a helpful customer response (unless there are threats to physical integrity). The response must:
            - Be compassionate and supportive
            - Provide clear instructions for self-exclusion via Arena - Discord ticket
            - Include the Gambling Therapy website: www.gamblingtherapy.org
            - Offer both permanent and limited timeout options
            - Emphasize the 24-hour implementation timeframe
            - Reference the SEPARATE Self-Exclusion Policy document (NOT section 4.7 of T&C)
            
            SPECIAL CASE - INSULTS/ABUSIVE LANGUAGE: For communications containing insults, profanity, or abusive language (but NO physical threats):
            - Assign HIGH severity (NOT Critical)
            - ALWAYS provide a professional customer response that:
              * Acknowledges their frustration and shows empathy
              * De-escalates the situation with calming language
              * Clearly states that abusive language is unacceptable (FIRST WARNING)
              * Explains that repeated incidents will result in account closure escalation
              * Redirects focus to resolving their actual underlying issue
              * Maintains professional, respectful tone throughout
            - Do NOT escalate to management - handle with warning response
            - Only escalate to Critical if physical threats are present
            
            For other "Critical" severity cases, the response should be a placeholder like "Do not reply. Await instructions from a C-Level employee."
            5.  "escalation_email": A proposed email to escalate the case to a C-Level employee. It must have a clear subject line and a body summarizing the incident, potential risk, and recommended action. Do NOT specify which department or team - simply refer to "C-Level employee" for escalation.

            Here is the customer's communication:
            ---
            {customer_text}
            ---
            
            Additional context provided by CS Agent:
            ---
            {additional_context if additional_context.strip() else "No additional context provided."}
            ---
            
            IMPORTANT: Consider both the customer communication AND the additional context when determining severity and providing guidance. The additional context may reveal patterns, history, or circumstances that significantly impact the severity assessment.
            
            CUSTOMER RESPONSE REQUIREMENTS:
            - ALWAYS include the link https://metawin.com/terms-and-conditions/ in customer responses when policies are referenced
            - Use natural language like "as outlined in our Terms and Conditions (https://metawin.com/terms-and-conditions/)"
            - Include the link even for simple policy questions to encourage customers to review full terms
            """
            
            try:
                # --- API Call ---
                response = model.generate_content(prompt)
                
                # Store the analysis result in session state
                st.session_state['analysis_response'] = response.text
                st.session_state['analysis_available'] = True
                
                # --- Process the Response ---
                cleaned_response = response.text.strip().replace("```json", "").replace("```", "")
                data = json.loads(cleaned_response)

                # Store processed data in session state
                st.session_state['analysis_data'] = data
                st.session_state['timestamp'] = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

            except json.JSONDecodeError:
                st.error("❌ Error processing the AI's response. Could not decode JSON. Please try again.")
                with st.expander("Debug Information"):
                    st.code(response.text)
            except Exception as e:
                st.error(f"❌ An unexpected error occurred: {e}")

    else:
        st.warning("⚠️ Please paste the communication text before analyzing.")

# --- DISPLAY ANALYSIS RESULTS (ALWAYS SHOWN IF AVAILABLE) ---
if st.session_state.get('analysis_available', False) and st.session_state.get('analysis_data') is not None:
    data = st.session_state['analysis_data']
    
    # --- Severity Display with Custom Styling ---
    severity = data.get('severity', 'N/A')
    if "Critical" in severity:
        st.markdown(f'<div class="severity-critical">🚨 SEVERITY: {severity}</div>', unsafe_allow_html=True)
    elif "High" in severity:
        st.markdown(f'<div class="severity-high">⚠️ SEVERITY: {severity}</div>', unsafe_allow_html=True)
    elif "Medium" in severity:
        st.markdown(f'<div class="severity-medium">🟡 SEVERITY: {severity}</div>', unsafe_allow_html=True)
    else:
        st.markdown(f'<div class="severity-low">✅ SEVERITY: {severity}</div>', unsafe_allow_html=True)

    st.markdown(f"**Justification:** {data.get('severity_explanation', 'Not available.')}")
    st.markdown("---")

    # --- Three Column Layout ---
    col1, col2, col3 = st.columns([1, 1, 1])

    # --- Agent Guidance ---
    with col1:
        st.markdown("### 👨‍💼 CS Agent Guidance")
        guidance_text = data.get('agent_guidance', 'Not available.')
        
        # Ensure guidance_text is a string
        if not isinstance(guidance_text, str):
            guidance_text = str(guidance_text)
        
        # Format the guidance text with better structure
        # Clean any unwanted characters first
        guidance_text = guidance_text.replace('}', '').replace('{', '')
        formatted_guidance = guidance_text.replace('\n', '<br>')
        formatted_guidance = formatted_guidance.replace('- ', '<br>• ')
        formatted_guidance = formatted_guidance.replace('. ', '.<br><br>')
        
        # Split into sections if it contains common headings
        if 'Summary:' in formatted_guidance or 'Action:' in formatted_guidance:
            formatted_guidance = formatted_guidance.replace('Summary:', '<strong>📋 Summary:</strong>')
            formatted_guidance = formatted_guidance.replace('Action:', '<strong>⚡ Immediate Action:</strong>')
            formatted_guidance = formatted_guidance.replace('Policy:', '<strong>📖 Policy Reference:</strong>')
            formatted_guidance = formatted_guidance.replace('Reference:', '<strong>📖 Reference:</strong>')
        
        st.markdown(f"""
        <div class="guidance-box">
            <div style="line-height: 1.8; font-size: 15px; font-family: 'Segoe UI', sans-serif;">
                {formatted_guidance}
            </div>
        </div>
        """, unsafe_allow_html=True)

    # --- Customer Response ---
    with col2:
        st.markdown("### 🗣️ Proposed Customer Response")
        response_text = data.get('customer_response', 'Not available.')
        
        # Ensure response_text is a string
        if not isinstance(response_text, str):
            response_text = str(response_text)
        
        # Format response text with better structure
        # Clean any unwanted characters first
        response_text = response_text.replace('}', '').replace('{', '')
        formatted_response = response_text.replace('\n', '<br>')
        formatted_response = formatted_response.replace('. ', '.<br><br>')
        
        st.markdown(f"""
        <div class="response-box">
            <div style="line-height: 1.7; font-size: 14px; font-family: 'Segoe UI', sans-serif; text-align: justify;">
                {formatted_response}
            </div>
        </div>
        """, unsafe_allow_html=True)
        
        # Copy button for response text
        response_text_clean = response_text.replace('}', '').replace('{', '').replace('<br>', '\n').replace('<br/>', '\n')
        if st.button("📋 Copy Response", key="copy_response", help="Click to copy response text"):
            st.code(response_text_clean, language="text")
            st.success("✅ Response ready to copy! Select the text above and copy it.")

    # --- Escalation Email ---
    with col3:
        st.markdown("### 📧 Escalation Email")
        escalation_text = data.get('escalation_email', 'Not available.')
        
        # Ensure escalation_text is a string
        if not isinstance(escalation_text, str):
            escalation_text = str(escalation_text)
        
        # Format email with proper structure
        # Clean any unwanted characters first
        escalation_text = escalation_text.replace('}', '').replace('{', '')
        email_lines = escalation_text.split('\n')
        formatted_email = ""
        
        for line in email_lines:
            line = line.strip()
            if not line:
                formatted_email += '<br>'
            elif line.startswith('Subject:'):
                formatted_email += f'<div style="font-weight: bold; color: #1f77b4; margin-bottom: 15px; padding: 8px; background: #f0f8ff; border-radius: 4px;">📧 {line}</div>'
            elif line.startswith('To:') or line.startswith('From:') or line.startswith('CC:'):
                formatted_email += f'<div style="color: #666; margin-bottom: 8px; font-size: 14px;"><strong>{line.split(":")[0]}:</strong> {line.split(":", 1)[1] if ":" in line else ""}</div>'
            elif line.endswith(':') and len(line) < 30:
                formatted_email += f'<div style="font-weight: bold; margin-top: 20px; margin-bottom: 10px; color: #333; border-bottom: 1px solid #ddd; padding-bottom: 5px;">{line}</div>'
            elif line.startswith('-') or line.startswith('•'):
                formatted_email += f'<div style="margin-left: 20px; margin-bottom: 8px; line-height: 1.6;">• {line[1:].strip()}</div>'
            else:
                formatted_email += f'<div style="margin-bottom: 10px; line-height: 1.7; text-align: justify;">{line}</div>'
        
        st.markdown(f"""
        <div class="escalation-box">
            <div style="font-family: 'Segoe UI', sans-serif; font-size: 14px; background: white; padding: 15px; border-radius: 8px; border: 1px solid #e0e0e0;">
                {formatted_email}
            </div>
        </div>
        """, unsafe_allow_html=True)
        
        # Copy button for escalation email
        escalation_text_clean = escalation_text.replace('}', '').replace('{', '').replace('<br>', '\n').replace('<div style=', '\n').replace('</div>', '')
        # Clean HTML tags from email text
        escalation_text_clean = re.sub(r'<[^>]+>', '', escalation_text_clean)
        escalation_text_clean = escalation_text_clean.replace('📧 ', '').strip()
        
        if st.button("📋 Copy Email", key="copy_email", help="Click to copy escalation email"):
            st.code(escalation_text_clean, language="text")
            st.success("✅ Email ready to copy! Select the text above and copy it.")

    # --- Action Buttons ---
    st.markdown("---")
    col1, col2, col3, col4 = st.columns(4)

    with col1:
        if st.button("✅ Mark as Handled"):
            st.success("✅ Case marked as handled!")
    
    with col2:
        if st.button("📤 Export Report"):
            # Create downloadable report
            report = f"""
METAWIN COMPLIANCE ANALYSIS REPORT
==================================

Customer Communication:
{st.session_state.get('last_customer_text', '')[:200]}...

Severity Level: {severity}
Explanation: {data.get('severity_explanation', 'N/A')}

Agent Guidance:
{guidance_text}

Proposed Response:
{response_text}

Escalation Email:
{escalation_text}

Generated on: {st.session_state.get('timestamp', 'Unknown')}
            """
            st.download_button(
                label="📄 Download Report",
                data=report,
                file_name=f"compliance_report_{severity.lower().replace(' ', '_')}.txt",
                mime="text/plain"
            )
    
    with col3:
        if st.button("🔄 New Analysis"):
            st.session_state['analysis_available'] = False
            st.session_state['analysis_data'] = None
            st.rerun()
    
    with col4:
        if st.button("❌ Close Case", type="secondary"):
            st.session_state['analysis_available'] = False
            st.session_state['analysis_data'] = None
            st.rerun()

# --- Sidebar with Additional Info ---
with st.sidebar:
    # --- VERSION INFO IN SIDEBAR ---
    st.markdown(f"""
    ### 📱 App Version
    **{APP_VERSION}** ({LAST_UPDATED})
    
    **👨‍💻 Developer:** Rafael Gomez
    
    **🔥 Current Features:**
    """)
    
    for feature in FEATURES:
        st.markdown(f"- {feature}")
    
    st.markdown("---")
    st.markdown("### ℹ️ Quick Reference")
    
    st.markdown("""
    **Severity Levels:**
    - 🟢 **Low**: Info requests, policy questions, "Can I play from X?"
    - 🟡 **Medium**: Service complaints, complex questions needing investigation
    - 🟠 **High**: **ACTIVE** issues with money/access, withdrawal delays, blocked funds
    - 🔴 **Critical**: Legal threats, fraud accusations, security breaches
    
    **Key Distinctions:**
    - **"Can I play from Spain?"** = LOW (simple policy answer)
    - **"My withdrawal is pending 3 days"** = HIGH (active money issue)
    - **"I want to self-exclude"** = CRITICAL (but ALWAYS provide supportive response)
    - **Questions vs Active Problems** = Different severities
    - **Gambling problems** = ALWAYS provide help resources
    
    **Remember:**
    - Always follow company policies
    - Escalate when in doubt
    - Document all interactions
    - Maintain professional tone
    
    **Using Additional Context:**
    - Include player VIP status/tier
    - Add recent deposit/withdrawal history
    - Note previous support interactions
    - Mention account verification status
    - Include relevant game activity
    - Add any red flags or patterns
    
    **Official Metawin Policies:**
    - ✅ Terms & Conditions integrated
    - ✅ Withdrawal & verification policies
    - ✅ Dispute resolution procedures  
    - ✅ Account management rules
    - ✅ Self-exclusion policy included
    - 🔗 T&C link automatically included in responses
    - All responses based on official T&C
    """)
    
    st.markdown("---")
    st.markdown("**🔧 System Status**")
    st.success("AI Model: Active")
    st.info("Last Updated by Rafael Gomez: Today")

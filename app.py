import streamlit as st
import pandas as pd
from datetime import datetime, date

# =============================================================================
# 1. การตั้งค่าหน้าเว็บ
# =============================================================================
st.set_page_config(
    page_title="EduSmart - ระบบบันทึกการบ้าน & คอร์สเรียน",
    page_icon="📚",
    layout="wide"
)

# =============================================================================
# 2. ฐานข้อมูลจำลอง (Session State)
# =============================================================================
if 'homeworks' not in st.session_state:
    st.session_state.homeworks = [
        {"subject": "คณิตศาสตร์", "title": "แบบฝึกหัดเรื่อง แคลคูลัส 1", "due_date": date(2026, 9, 1), "status": "กำลังทำ"},
        {"subject": "ฟิสิกส์", "title": "รายงานเรื่อง การเคลื่อนที่แนวตรง", "due_date": date(2026, 8, 30), "status": "ยังไม่เริ่ม"}
    ]

if 'weakness_data' not in st.session_state:
    st.session_state.weakness_data = {
        "วิชา": ["คณิตศาสตร์", "ฟิสิกส์", "เคมี", "ภาษาอังกฤษ"],
        "คะแนน (%)": [85, 45, 60, 90]
    }

if 'messages' not in st.session_state:
    st.session_state.messages = [
        {"role": "assistant", "content": "สวัสดีครับน้องๆ มีข้อสงสัยเรื่องการบ้านหรือเนื้อหาวิชาไหน สอบถามพี่ติวเตอร์แอดมินได้เลยนะครับ!"}
    ]

# =============================================================================
# 3. แถบเมนูด้านข้าง
# =============================================================================
st.sidebar.title("📌 เมนูหลัก")
menu = st.sidebar.radio(
    "เลือกหน้าต่างที่ต้องการ:",
    [
        "🏠 หน้าแรก & แจ้งเตือน", 
        "📝 บันทึกการบ้าน", 
        "📖 คอร์สเรียนเสริม & สรุป", 
        "💬 ถามพี่ติวเตอร์ (Admin)", 
        "✏️ แบบฝึกหัด & วิเคราะห์จุดอ่อน"
    ]
)

# =============================================================================
# 4. ส่วนการทำงานของแต่ละหน้า
# =============================================================================

# --- หน้าที่ 1: หน้าแรก & แจ้งเตือน ---
if menu == "🏠 หน้าแรก & แจ้งเตือน":
    st.title("🏠 แดชบอร์ดภาพรวม & แจ้งเตือนกำหนดส่ง")
    st.markdown("---")
    
    today = date.today()
    urgent_tasks = [hw for hw in st.session_state.homeworks if (hw['due_date'] - today).days <= 3 and hw['status'] != "เสร็จแล้ว"]
    
    col1, col2, col3 = st.columns(3)
    col1.metric("การบ้านทั้งหมด", len(st.session_state.homeworks))
    col2.metric("งานเร่งด่วน (ส่งใน 3 วัน)", len(urgent_tasks))
    col3.metric("สถานะระบบ", "พร้อมใช้งาน 🟢")
    
    st.subheader("🔔 แจ้งเตือนกำหนดส่งการบ้าน")
    if urgent_tasks:
        for task in urgent_tasks:
            days_left = (task['due_date'] - today).days
            if days_left < 0:
                st.error(f"🚨 **{task['subject']}**: {task['title']} (เลยกำหนดส่งมา {abs(days_left)} วันแล้ว!)")
            else:
                st.warning(f"⏰ **{task['subject']}**: {task['title']} (เหลือเวลาอีก {days_left} วัน - กำหนดส่ง {task['due_date']})")
    else:
        st.success("🎉 ไม่มีรายการบ้านที่ต้องส่งเร่งด่วนในขณะนี้!")

# --- หน้าที่ 2: บันทึกการบ้าน ---
elif menu == "📝 บันทึกการบ้าน":
    st.title("📝 บันทึกและจัดการการบ้าน")
    
    with st.expander("➕ เพิ่มการบ้านใหม่", expanded=True):
        with st.form("add_hw_form"):
            col_a, col_b = st.columns(2)
            subject = col_a.text_input("ชื่อวิชา")
            title = col_b.text_input("รายละเอียดการบ้าน/งาน")
            due_date = st.date_input("กำหนดส่ง", min_value=date.today())
            submit = st.form_submit_button("บันทึกการบ้าน")
            
            if submit and subject and title:
                st.session_state.homeworks.append({
                    "subject": subject,
                    "title": title,
                    "due_date": due_date,
                    "status": "ยังไม่เริ่ม"
                })
                st.success("บันทึกข้อมูลเรียบร้อยแล้ว!")
                st.rerun()

    st.subheader("📋 รายการการบ้านทั้งหมด")
    if st.session_state.homeworks:
        df_hw = pd.DataFrame(st.session_state.homeworks)
        st.dataframe(df_hw, use_container_width=True)
    else:
        st.info("ยังไม่มีข้อมูลการบ้าน")

# --- หน้าที่ 3: คอร์สเรียนเสริม & สรุป ---
elif menu == "📖 คอร์สเรียนเสริม & สรุป":
    st.title("📖 คอร์สเรียนเสริม และสรุปเนื้อหา")
    
    tab1, tab2 = st.tabs(["🎥 คอร์สเรียนวิดีโอ", "📄 เอกสารสรุปเนื้อหา"])
    
    with tab1:
        st.subheader("บทเรียนวิดีโอแนะนำ")
        col_v1, col_v2 = st.columns(2)
        with col_v1:
            st.markdown("### 📐 คณิตศาสตร์: แคลคูลัสเบื้องต้น")
            st.video("https://www.youtube.com/watch?v=dQw4w9WgXcQ")
            st.caption("ติวเตอร์: พี่ป็อป")
        with col_v2:
            st.markdown("### ⚡ ฟิสิกส์: กฎการเคลื่อนที่ของนิวตัน")
            st.video("https://www.youtube.com/watch?v=dQw4w9WgXcQ")
            st.caption("ติวเตอร์: พี่เกรท")
            
    with tab2:
        st.subheader("สรุปเนื้อหาสำคัญ (Cheat Sheets)")
        st.download_button(
            label="📥 ดาวน์โหลดสรุปสูตรคณิตศาสตร์ (PDF)",
            data="ไฟล์สรุปสูตรคณิตศาสตร์แบบย่อ...",
            file_name="math_summary.txt"
        )
        st.info("💡 **สรุปฟิสิกส์น่ารู้:** F = ma, v = u + at, s = ut + 0.5at^2")

# --- หน้าที่ 4: ถามพี่ติวเตอร์ ---
elif menu == "💬 ถามพี่ติวเตอร์ (Admin)":
    st.title("💬 แชทสอบถามพี่ติวเตอร์ประจำการ")
    
    for msg in st.session_state.messages:
        st.chat_message(msg["role"]).write(msg["content"])

    if user_input := st.chat_input("พิมพ์คำถามของคุณที่นี่..."):
        st.session_state.messages.append({"role": "user", "content": user_input})
        st.chat_message("user").write(user_input)
        
        reply = f"พี่ติวเตอร์ได้รับคำถามเรื่อง '{user_input}' แล้วครับ! จะรีบตอบกลับให้เร็วที่สุดครับ"
        st.session_state.messages.append({"role": "assistant", "content": reply})
        st.chat_message("assistant").write(reply)

# --- หน้าที่ 5: แบบฝึกหัด & วิเคราะห์จุดอ่อน ---
elif menu == "✏️ แบบฝึกหัด & วิเคราะห์จุดอ่อน":
    st.title("✏️ แบบฝึกหัด และระบบวิเคราะห์จุดอ่อน")
    
    st.subheader("🧪 ทดสอบความรู้ท้ายบท: ฟิสิกส์")
    with st.form("quiz_form"):
        q1 = st.radio("ข้อ 1: หน่วยของแรงตามระบบ SI คืออะไร?", ["จูล (J)", "นิวตัน (N)", "วัตต์ (W)"])
        q2 = st.radio("ข้อ 2: สูตรการหาความเร็วคือข้อใด?", ["v = s / t", "v = s * t", "v = m * a"])
        quiz_submit = st.form_submit_button("ส่งคำตอบ")
        
        if quiz_submit:
            score = 0
            if q1 == "นิวตัน (N)": score += 1
            if q2 == "v = s / t": score += 1
            st.success(f"คุณได้คะแนน {score}/2 คะแนน!")
            
    st.markdown("---")
    st.subheader("📊 วิเคราะห์จุดอ่อนรายวิชา")
    
    df_weak = pd.DataFrame(st.session_state.weakness_data)
    
    # เปลี่ยนมาใช้ กราฟแท่งพื้นฐานของ Streamlit แทน Plotly (ไม่ต้องลง library เพิ่ม)
    st.bar_chart(df_weak.set_index("วิชา"))
    
    weakest_subject = df_weak.loc[df_weak['คะแนน (%)'].idxmin()]
    st.warning(f"⚠️ **วิชาที่ควรเน้นทบทวน:** {weakest_subject['วิชา']} (ได้คะแนนเฉลี่ยเพียง {weakest_subject['คะแนน (%)']}%)")

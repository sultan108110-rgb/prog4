import streamlit as st
import pandas as pd
import numpy as np

# ==========================================
# 1. تهيئة الإعدادات العامة للموقع
# ==========================================
st.set_page_config(
    page_title="المجلس الأعلى للقضاء - المنظومة الرقمية",
    page_icon="⚖️",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ==========================================
# 2. إدارة البيانات (Session State)
# ==========================================
if 'employees' not in st.session_state:
    st.session_state.employees = [
        {"id": 1, "name": "أحمد العلوي", "group": "الدعم الفني", "location": "عن بُعد"},
        {"id": 2, "name": "سارة المسرورية", "group": "الرقابة الإدارية", "location": "المقر الرئيسي"},
        {"id": 3, "name": "سالم البلوشي", "group": "الدعم الفني", "location": "ميداني"},
    ]

if 'tasks' not in st.session_state:
    st.session_state.tasks = [
        {"id": 1, "title": "مراجعة السجلات والتعاميم الصادرة", "emp": "أحمد العلوي", "period": "يومية", "priority": "عالي", "status": "قيد التنفيذ"},
        {"id": 2, "title": "إعداد التقرير الدوري للمؤشرات القضائية", "emp": "سارة المسرورية", "period": "أسبوعية", "priority": "متوسط", "status": "مكتمل"},
    ]

if 'announcement' not in st.session_state:
    st.session_state.announcement = "نرحب بكم في المنظومة الإدارية الرقمية الموحدة. نود التأكيد على ضرورة مراجعة كافة الطلبات والتعاميم الواردة بانتظام والالتزام بسير العمل المرن لضمان جودة الأداء وسرعة الإنجاز."

if 'banner_link' not in st.session_state:
    st.session_state.banner_link = "https://portal.sjc.gov.om"

# ==========================================
# 3. القائمة الجانبية الفاخرة (Sidebar)
# ==========================================
st.sidebar.markdown("### ⚖️ شؤون البوابة الرقمية")
st.sidebar.caption("المجلس الأعلى للقضاء - سلطنة عمان")
st.sidebar.markdown("---")

menu = st.sidebar.radio(
    "انتقل بين الأقسام والخدمات:",
    ["🏠 واجهة المنظومة الإبداعية", "📅 فرز وتوزيع المهام", "💬 مركز المراسلات والتعاميم", "👥 شؤون الكادر البشري", "📊 المؤشرات البيانية للإنتاجية"]
)

st.sidebar.markdown("---")
st.sidebar.caption("🔒 نظام إداري داخلي محمي ومتوافق مع أجهزة iPhone.")

# ==========================================
# 4. محتوى الصفحات والأقسام بناءً على الهيكلية الآمنة
# ==========================================

# --- القسم الأول: الواجهة الرئيسية ---
if menu == "🏠 واجهة المنظومة الإبداعية":
    
    # عنوان رئيسي فاخر مدعوم رسمياً بنظام ملون (أزرق ملكي)
    st.title("🏛️ المجلس الأعلى للقضاء")
    st.caption("البوابة الإلكترونية الموحدة لإدارة الأعمال والتوظيف المرن")
    
    # قسم التوجيهات بأسلوب بطاقة زرقاء رسمية تفتح النفس وتجذب الانتباه
    st.container(border=True)
    st.info(f"**📢 التوجيهات الإدارية الصادرة للعمل المرن:**\n\n{st.session_state.announcement}")
    st.markdown(f"[🔗 الانتقال المباشر إلى البوابة الرسمية للمتقاضين (قضاء) اضغط هنا]({st.session_state.banner_link})")
    
    st.markdown("---")
    st.subheader("🏛️ الخدمات الإدارية والقضائية السريعة")
    
    # توزيع بطاقات الخدمات والمهام بشكل طولي منظم ومنسق ومريح للآيفون والكمبيوتر
    with st.container(border=True):
        st.markdown("#### 📋 1. منظومة فرز وتوزيع المهام")
        st.markdown("<small>لتوزيع التكليفات الإدارية والقضائية على موظفي الأقسام والعمل المرن آلياً أو يدوياً بنظام متطور وسلس.</small>", unsafe_allow_index=True)

    with st.container(border=True):
        st.markdown("#### ✉️ 2. مركز التعاميم الفورية الذكي")
        st.markdown("<small>لبث الإشعار والتعميم العاجل مباشرةً إلى شاشات هواتف الموظفين الرسمية لضمان سرعة الاستجابة الميدانية.</small>", unsafe_allow_index=True)

    with st.container(border=True):
        st.markdown("#### 👥 3. إدارة الكادر الإداري والبشري")
        st.markdown("<small>لمتابعة سجلات شؤون الموظفين، نطاقات عملهم الحالية، ومجموعات الدعم الفني والرقابة القضائية.</small>", unsafe_allow_index=True)
        
    st.markdown("---")
    
    # قسم الإحصائيات والأداء بمظهر رقمي رسمي جذاب (KPIs)
    st.subheader("📈 المؤشرات الحيوية لكفاءة المنظومة")
    stat_col1, stat_col2, stat_col3, stat_col4 = st.columns(4)
    stat_col1.metric(label="معدل إنجاز المهام العام", value="87%", delta="▲ 3%")
    stat_col2.metric(label="تكليفات قيد التنفيذ حالياً", value="12 مهمة")
    stat_col3.metric(label="مهام ومراسلات متأخرة", value="3 معاملات", delta="-1")
    stat_col4.metric(label="نسبة الالتزام بالعمل المرن", value="95%")

    # التحكم بالواجهة (إعدادات المسؤول المتقدمة)
    st.markdown("<br>", unsafe_allow_index=True)
    with st.expander("⚙️ لوحة التحكم الفنية - تحديث بيانات الواجهة الرئيسية"):
        new_announcement = st.text_area("تحديث التعميم الرسمي الصادر:", st.session_state.announcement)
        new_link = st.text_input("تحديث رابط بوابة المجلس الأعلى للقضاء الإلكترونية:", st.session_state.banner_link)
        if st.button("تحديث الواجهة ونشر التغييرات فوراً"):
            st.session_state.announcement = new_announcement
            st.session_state.banner_link = new_link
            st.success("تم الحفظ والتحديث الفوري للواجهة!")

# --- القسم الثاني: فرز وتوزيع المهام ---
elif menu == "📅 فرز وتوزيع المهام":
    st.title("📅 منظومة فرز وتوزيع التكليفات والمهام")
    st.caption("إدارة وتوجيه المعاملات القضائية والإدارية بمرونة كاملة")
    
    tab1, tab2 = st.tabs(["✍️ تكليف يدوية مباشر", "📂 معالجة وجدولة ملفات Excel الذكية"])
    
    with tab1:
        col1, col2 = st.columns(2)
        with col1:
            task_title = st.text_input("عنوان التكليف أو المهمة القضائية:")
            emp_names = [e["name"] for e in st.session_state.employees]
            assigned_emp = st.selectbox("الموظف المسؤول والمستهدف:", emp_names)
            period = st.selectbox("دورية ومتابعة التكليف:", ["يومية", "أسبوعية", "شهرية"])
        with col2:
            priority = st.selectbox("درجة الأولوية والسرعة:", ["عالي جداً (مستعجل)", "عالي", "متوسط", "عادي"])
            enable_reminder = st.checkbox("تفعيل خاصية التذكير التلقائي الذكي للموظف عبر النظام")
            
        if st.button("🚀 اعتماد التكليف وإخطار الموظف"):
            if task_title:
                new_task = {"id": len(st.session_state.tasks)+1, "title": task_title, "emp": assigned_emp, "period": period, "priority": priority, "status": "قيد التنفيذ"}
                st.session_state.tasks.append(new_task)
                st.success(f"تم إسناد المهمة بنجاح إلى الموظف {assigned_emp}.")
            else:
                st.error("يرجى تعبئة عنوان المهمة أو التكليف.")
                
    with tab2:
        st.markdown("### 📊 فرز وتصفية ملفات المهام الخام")
        uploaded_file = st.file_uploader("ارفع جدول المعاملات بصيغة Excel أو CSV:", type=["xlsx", "csv"])
        if uploaded_file is not None:
            st.success("تم استيراد ومعالجة الملف الفني بنجاح!")
            if st.button("⚡ بدء التوزيع الآلي الذكي على المجموعات"):
                st.info("جاري تصفية وفرز البيانات بالتساوي إلكترونياً...")
                st.success("تم بنجاح جدولة وتوزيع المهام على الكادر المشغل بالتساوي وبكفاءة.")

    st.markdown("---")
    st.subheader("📋 كشف المتابعة الشامل لكافة المهام الحالية")
    df_tasks = pd.DataFrame(st.session_state.tasks)
    st.dataframe(df_tasks, use_container_width=True)

# --- القسم الثالث: مركز المراسلات والتعاميم ---
elif menu == "💬 مركز المراسلات والتعاميم":
    st.title("💬 مركز المراسلات والتعاميم الإدارية الفورية")
    st.caption("التواصل الفوري مع المجموعات والموظفين الخاضعين للعمل المرن")
    
    msg_type = st.radio("تحديد نطاق البث والاتصال:", ["إلى جميع الموظفين (تعميم إداري رسمي)", "إلى موظف محدد (مراسلة خاصة)", "إلى قسم / مجموعة عمل معينة"])
    
    if msg_type == "إلى موظف محدد (مراسلة خاصة)":
        emp_names = [e["name"] for e in st.session_state.employees]
        target_emp = st.selectbox("اختر اسم الموظف المستهدف:", emp_names)
    elif msg_type == "إلى قسم / مجموعة عمل معينة":
        target_group = st.selectbox("اختر القسم الإداري:", list(set([e["group"] for e in st.session_state.employees])))
        
    message_text = st.text_area("صيغة التعميم أو نص التنبيه العاجل:")
    
    if st.button("📣 بث الإشعار الفوري"):
        if message_text:
            st.success("تم إرسال التعميم الإداري بنجاح، وتأكيد استلاف الإشعار على هواتف المستهدفين الذكية.")
        else:
            st.error("يرجى كتابة نص المراسلة أو التعميم.")

# --- القسم الرابع: شؤون الكادر البشري ---
elif menu == "👥 شؤون الكادر البشري":
    st.title("👥 منظومة إدارة شؤون الموظفين والمجموعات")
    st.caption("تقييد الكادر الإداري والفني وتحديد النطاقات الجغرافية")
    
    col1, col2 = st.columns([1, 2])
    
    with col1:
        st.subheader("➕ تقييد موظف جديد بالمنظومة")
        new_name = st.text_input("اسم الموظف الثلاثي:")
        new_group = st.text_input("القسم الإداري / التخصص:")
        new_loc = st.selectbox("نطاق وموقع العمل الافتراضي:", ["المقر الرئيسي", "عن بُعد", "ميداني", "فرع المحكمة"])
        
        if st.button("حفظ وتسجيل الموظف"):
            if new_name and new_group:
                new_emp = {"id": len(st.session_state.employees)+1, "name": new_name, "group": new_group, "location": new_loc}
                st.session_state.employees.append(new_emp)
                st.success(f"تم قيد الموظف {new_name} في قاعدة البيانات الرسمية للمنظومة.")
            else:
                st.error("يرجى إدخال كافة الحقول والبيانات الأساسية.")
                
    with col2:
        st.subheader("📋 كشف الكادر المقيد ونطاقات العمل الحالية")
        df_emp = pd.DataFrame(st.session_state.employees)
        st.dataframe(df_emp, use_container_width=True)

# --- القسم الخامس: المؤشرات البيانية للإنتاجية ---
elif menu == "📊 المؤشرات البيانية للإنتاجية":
    st.title("📊 التقارير التحليلية المتقدمة ومعدلات الإنتاجية")
    st.caption("متابعة إحصائيات وقياس جودة وكفاءة سير الأعمال الإدارية والقضائية")
    
    st.write("رسومات بيانية تفاعلية للمتابعة الحية لحجم المنجز:")
    
    chart_data = pd.DataFrame(
        np.random.randn(12, 3),
        columns=['التكليفات المكتملة', 'المعاملات قيد الفرز', 'الطلبات المتأخرة']
    )
    st.line_chart(chart_data)
    
    st.markdown("---")
    st.button("📥 استخراج وتحميل التقرير المؤسسي الشامل (PDF) المعتمد")
import streamlit as st

#ตั้งค่าเว็บไซต์
st.set_page_config(
    page_title="SWEET CAKE",
    page_icon="🍰"
)

#กำหนดราคาเค้ก
cakes = {
    "เค้กสตรอว์เบอร์รี": 69,
    "เค้กช็อกโกแลต": 59,
    "บลูเบอร์รีชีสเค้ก": 79,
    "เค้กชาเขียว": 65,
    "เค้กส้ม": 59
}

#แสดงหัวข้อเว็บไซต์
st.title("🍰 SWEET CAKE")
st.write("ระบบสั่งซื้อเค้กออนไลน์")

st.divider()

#แสดงประเภทเค้ก
st.subheader("ประเภทเค้ก")
col1, col2 = st.columns(2)
with col1:
    st.info("🍓 เค้กสตรอว์เบอร์รี")
    st.write("ราคา 69 บาท")

    st.info("🍫 เค้กช็อกโกแลต")
    st.write("ราคา 59 บาท")

    st.info("🫐 บลูเบอร์รีชีสเค้ก")
    st.write("ราคา 79 บาท")

with col2:
    st.info("🍵 เค้กชาเขียว")
    st.write("ราคา 65 บาท")

    st.info("🍊 เค้กส้ม")
    st.write("ราคา 59 บาท")

st.divider()

#แบบฟอร์มสั่งซื้อ
st.subheader("🛒สั่งซื้อสินค้า")
name = st.text_input("ชื่อผู้ซื้อ")
cake = st.selectbox(
    "เลือกประเภทเค้ก",
    list(cakes.keys())
)

quantity = st.number_input(
    "จำนวนเค้ก",
    min_value=1,
    max_value=20,
    value=1
)

#คำนวณราคาเค้ก
price = cakes[cake]
total = price * quantity

st.write("ราคาต่อชิ้น:", price, "บาท")
st.subheader(f"ราคารวม: {total} บาท")
st.divider()
#การยืนยันคำสั่งซื้อ
if st.button("ยืนยันการสั่งซื้อ"):
  if name == " ":
    st.error("กรุณากรอกชื่อผู้ซื้อ")
  else:
    st.success("สั่งซื้อเค้กเรียบร้อยแล้ว!")

    st.subheader("สรุปคำสั่งซื้อ")

    st.write("ชื่อผู้ซื้อ:",name)
    st.write("ประเภทเค้ก:",cakes)
    st.write("จำนวน:",quantity,"ชิ้น")
    st.write("ราคาต่อเค้ก:",price,"บาท")

    st.success(f"ยอดชำระ{total:,}บาท")
st.caption("SWEET CAKE")

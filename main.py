import cv2
import numpy as np
import streamlit as st

up = st.file_uploader("Upload image", ["png", "jpg", "jpeg"])

if up:
    img = cv2.imdecode(np.frombuffer(up.read(), np.uint8), cv2.IMREAD_COLOR)
else:
    img = cv2.imread(r"C:\Users\shrey\Downloads\signature.png")

if img is None:
    st.stop()

t = st.slider("Threshold", 0, 255, 97)
c = st.color_picker("Pen color", "#0000FF")

r = int(c[1:3], 16)
g = int(c[3:5], 16)
b = int(c[5:7], 16)

gimg = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
_, th = cv2.threshold(gimg, t, 255, cv2.THRESH_BINARY)

out = cv2.cvtColor(th, cv2.COLOR_GRAY2BGRA)
out[th == 255, 3] = 0

pen = out[:, :, 3] != 0
out[pen, 0] = b
out[pen, 1] = g
out[pen, 2] = r

st.image(cv2.cvtColor(out, cv2.COLOR_BGRA2RGBA))

loc = st.text_input("Save folder (inside C:\\Users\\shrey)", "Downloads")
name = st.text_input("File name", "signature_colored.png")

if st.button("Save"):
    cv2.imwrite("C:\\Users\\shrey\\" + loc + "\\" + name, out)
    st.success("Saved")

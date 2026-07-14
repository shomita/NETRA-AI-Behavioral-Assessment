import streamlit as st
import json
from database.db import get_connection

st.set_page_config(page_title="NETRA Assessment Report",page_icon="📊",layout="wide")

st.title("📊 NETRA Assessment Report")
st.caption("AI-Powered Behavioral Interview Evaluation")

conn=get_connection()
cur=conn.cursor()
cur.execute("""SELECT transcript,duration,word_count,wpm,speaking_pace,pause_score,fillers,
eye_contact,blink_rate,head_orientation,engagement_score,presence,deep_listening,observations
FROM assessments ORDER BY id DESC LIMIT 1""")
row=cur.fetchone()
conn.close()

if not row:
    st.warning("No assessment report found.")
    st.stop()

transcript,duration,word_count,wpm,pace,pause,fillers,eye,blink,head,eng,presence,deep,obs=row
fillers=json.loads(fillers)
obs=json.loads(obs) if isinstance(obs,str) else obs

overall=round(((presence+deep)/10)*100)

st.success("Assessment Status: Completed")
st.subheader("Overall Performance")
st.progress(overall/100)
st.metric("Overall Score",f"{overall}%")

c1,c2=st.columns(2)
with c1:
    st.metric("Presence",f"{presence}/5")
with c2:
    st.metric("Deep Listening",f"{deep}/5")

st.divider()
st.subheader("🎤 Voice Analysis")
a,b,c=st.columns(3)
a.metric("Duration",f"{duration:.1f} sec")
a.metric("Word Count",word_count)
b.metric("Words / Minute",wpm)
b.metric("Speaking Pace",pace)
c.metric("Pause Score",pause)
c.metric("Filler Words",sum(fillers.values()) if isinstance(fillers,dict) else 0)

st.divider()
st.subheader("😊 Facial Analysis")
a,b=st.columns(2)
a.metric("Eye Contact",f"{eye}%")
a.metric("Engagement",eng)
b.metric("Blink Rate",blink)
b.metric("Head Orientation",head)

st.divider()
st.subheader("🤖 AI Behavioral Observations")
if isinstance(obs,list):
    for o in obs:
        st.info(o)
else:
    st.write(obs)

with st.expander("📝 Interview Transcript"):
    st.write(transcript)

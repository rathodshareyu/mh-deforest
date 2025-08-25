pip install plotly
pip install opencv-python
pip install opencv-python-headless
pip install streamlit-oauth
python -c "from streamlit_oauth import OAuth2Component; print('✅ Import works')"

pip install -r requirements.txt
git add requirements.txt
git commit -m "Fix OAuth package name"
git push origin main

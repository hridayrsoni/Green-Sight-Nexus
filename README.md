# GreenSight Nexus — Starter Website

A beginner-friendly Streamlit prototype for the GreenSight Nexus student project.

## Included
- Nature-inspired multi-page website
- Tree Health AI image-upload interface (model connection comes later)
- Urban Green prototype score calculator with an explicitly illustrative formula
- Insights and About pages

## Run it on your laptop
1. Install Python 3.10 or newer.
2. Extract this ZIP folder.
3. Open Terminal / Command Prompt inside the extracted `GreenSight_Nexus` folder.
4. Install dependencies:

   `pip install -r requirements.txt`

5. Start the website:

   `streamlit run app.py`

6. A browser tab should open with the website.

## Important project honesty note
The tree-health classifier and the required regression/classification models are not trained or connected in this starter version. The Urban Green score is a transparent illustrative formula, not an ML prediction. The Insights chart uses example values. These will be replaced with documented datasets and trained models as development proceeds.

## Next development milestones
1. Find and review suitable labelled leaf-image datasets.
2. Train and evaluate a binary tree-leaf image classifier.
3. Find a documented urban environmental dataset with compatible location/time fields.
4. Build and evaluate a regression model and an area-priority classification model.
5. Connect the models and show evaluation metrics and limitations in the website.

Project: ciaodvd-recommender-system

Members: Eon

Dataset description: The dataset used in this project is a cleaned subset of the MovieLens ratings dataset. It contains:
userId – unique identifier for each user, movieId – unique identifier for each movie, rating – rating from 1 to 5, timestamp – time the rating was made

Install dependencies: 
git clone (https://github.com/grante3-ux/ciaodvd-recommender-system)
cd ciaodvd-recommender-system
pip install -r requirements.txt

Run the Code:
Run notebooks in order:
EDA.ipynb  → Preprocessing.ipynb → Usercf.ipynb → Svd_model.ipynb → Global_average.ipynb → Evaluation.ipynb

Results: 
| Model | RMSE | MAE |
|-------|------|------|
| Global Average | 1.088771 | 0.841573 |
| User-Based CF | 1.083588| 0.819734 |
| SVD | 0.948682 | 0.730327 |

Best Model: SVD

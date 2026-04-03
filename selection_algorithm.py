import torch
import random
import numpy as np
from sentence_transformers import SentenceTransformer
from sklearn.cluster import KMeans
questions=[

   "Do you like socialising and meeting new peopls?",
   "Do you like atteding parties on frequent basis?",
   "Are tou intersted in maths heavy courses?",
   "Do you get dsitracted easiky while working?",
   "Do you ahave troube focuing on a partciular task?"

]
number_of_questions=len(questions)
number_of_clusters=6
model=SentenceTransformer('all-MiniLM-L6-v2')
embeddings=model.encode(questions)
kmeans=KMeans(n_clusters=number_of_clusters,random_state=42)
labels=kmeans.fit_predict(embeddings)

clustered_questions={}

for i, label in range(number_of_questions):
    if label not in clustered_questions:
        clustered_questions[label]=[]
        clustered_questions[label].append({
            "question":{questions[i]},
            "cluster_number":{label},
            "question_id":{i}}
 
        )
    if label in clustered_questions:
        clustered_questions[label].append({
            "question":{questions[i]},
            "cluster_number":{label},
            "question_id":{i}}
        )

next_questions=[]
for cluster in range(number_of_clusters):
    radii=0.5
    main_cluster_number=clustered_questions[cluster].cluster_number
    for cluster in range(number_of_clusters):
        if clustered_questions[cluster].cluster_number==main_cluster_number:
            continue
        else :
            for questions in cluster:
                question_distance=embeddings[clustered_questions[cluster][questions]]
                if question_distance>=radii and questions not in next_questions:
                    next_questions.append(questions)
                else:
                    continue

next_question_to_ask=random.choice(next_questions)


def generate_radius(prev_question_score:float ,current_ability:float,k:1.5,cluster_id:int):
    z=-(current_ability-prev_question_score)
    interest_probability=1/(1+np.exp(z))    
    #how more likely can it answer the new question
    
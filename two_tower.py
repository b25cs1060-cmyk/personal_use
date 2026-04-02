

import torch
import torch.nn as nn
import torch.nn.functional as F

class TwoTower(nn.Module):
    def __init__(self,number_user_ids,number_item_ids,dimensions):
        super().__init__()
        self.user_ids=nn.Embedding(number_user_ids,dimensions)
        self.user_ids_linearised=nn.Linear(dimensions,dimensions)
        self.item_ids=nn.Embedding(number_item_ids,dimensions)
        self.item_ids_linearised=nn.Linear(dimensions,dimensions)

    def forward(self,data_users,data_items):
        user_vectors=self.user_ids_linearised(self.user_ids(data_users))
        item_vectors=self.item_ids_linearised(self.item_ids(data_items))
        user_vectors_normalised=F.normalize(user_vectors,p=2,dim=1)
        #d=1 suggest normalizing across the rows
        item_vectors_normalised=F.normalize(item_vectors,p=2,dim=1)

        return user_vectors_normalised,item_vectors_normalised



def calculate_loss(user_vectors_normalised,item_vectors_normalised,temperature=0.07):
        logits=torch.matmul(user_vectors_normalised,item_vectors_normalised.T)
        batch_size=user_vectors_normalised.shape[0]
        labels= torch.arange(batch_size).to(user_vectors_normalised.device)
        loss=F.cross_entropy(logits,labels)  
        return loss

data_user=torch.tensor([10,42,5,99]) 
data_items=torch.tensor([500,12,88,3])
number_user_ids=100
number_item_ids=501
number_of_features=64 #this defines the number of parmeters used for building of both the towers 
model=TwoTower(number_user_ids,number_item_ids,number_of_features)
user_vectors_normalised,item_vectors_normalised=model(data_user,data_items)
loss=calculate_loss(user_vectors_normalised,item_vectors_normalised)


optimizer = torch.optim.Adam(model.parameters(), lr=0.001)
optimizer.zero_grad()
loss.backward()
optimizer.step()

print(f"Batch Loss: {loss.item():.4f}")    

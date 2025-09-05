#!/usr/bin/env python
# coding: utf-8

# In[2]:


import ipywidgets as widgets
from IPython.display import display
import pandas as pd

# Store student responses
responses = []

# Question
question = widgets.Label(value="Which goods do you need most this week?")

# Multiple choice options
options = ['Wheat', 'Tools', 'Firewood', 'Milk', 'Labor']
dropdown = widgets.Dropdown(options=options, description='Choose:')

# Submit button
submit = widgets.Button(description="Submit")

# Function to store answers
def on_submit(b):
    responses.append(dropdown.value)
    print(f"Recorded: {dropdown.value}")

submit.on_click(on_submit)

# Display widgets
display(question, dropdown, submit)


# In[4]:


import matplotlib.pyplot as plt

def plot_results():
    df = pd.Series(responses).value_counts()
    df.plot(kind='bar', color='skyblue', title='Goods Needed This Week')
    plt.show()

plot_results()


# In[5]:


get_ipython().system('pip install voila')


# In[6]:


get_ipython().system('voila my_dashboard.ipynb')


# In[ ]:





#!/usr/bin/env python
# coding: utf-8

# In[13]:


from urllib.request import urlopen
import json
import pandas as pd
from shapely.geometry import shape
import plotly.graph_objects as go
import plotly.express as px
import matplotlib.pyplot as plt
from plotly.offline import plot


# In[14]:


url = "https://france-geojson.gregoiredavid.fr/repo/regions/ile-de-france/departements-ile-de-france.geojson"
with urlopen(url) as response:
    body = response.read()
geo_json = json.loads(body)
geo_json


# In[15]:


df = pd.read_csv("updated.csv")
df.head()


# In[ ]:





# In[16]:


min_2012 = df['polluants_2012'].min()
max_2012 = df['polluants_2012'].max()
print(max_2012)
min_2013 = df['polluants_2013'].min()
max_2013 = df['polluants_2013'].max()
print(max_2013)
min_2014 = df['polluants_2014'].min()
max_2014 = df['polluants_2014'].max()
print(max_2014)
min_2015 = df['polluants_2015'].min()
max_2015 = df['polluants_2015'].max()
print(max_2015)
min_2016 = df['polluants_2016'].min()
max_2016 = df['polluants_2016'].max()
print(max_2016)
min_2017 = df['polluants_2017'].min()
max_2017 = df['polluants_2017'].max()
print(max_2017)


# In[17]:


fig = go.Figure()

fig.add_trace(go.Choroplethmapbox(
    geojson=geo_json,
    locations=df['departement'],
    featureidkey="properties.code",
    z=df['polluants_2012'],
    zmin= 0,
    zmax= 70,
    colorscale="YlGnBu",
    marker_opacity=0.7,
    marker_line_width=0.1,
    colorbar_title='Niveau des polluants en μm',
     
))


fig.update_layout(
    title='Évolution des NO2, PM10 et PM2.5 en 2012 en Île-de-France',
    mapbox_style="white-bg",
    mapbox_zoom=7.5,
    mapbox_center = {'lon': 2.49, 'lat': 48.69},
)

fig.update_layout(autosize=False,
                height=600,
                width=800,
                margin={"r":0,"t":80,"l":0,"b":0},
)

plot(fig)


# In[18]:


fig = go.Figure()

fig.add_trace(go.Choroplethmapbox(
    geojson=geo_json,
    locations=df['departement'],
    featureidkey="properties.code",
    z=df['polluants_2013'],
    zmin= 0,
    zmax= 70,
    colorscale="YlGnBu",
    marker_opacity=0.7,
    marker_line_width=0.1,
    colorbar_title='Niveau des polluants en μm',
     
))


fig.update_layout(
    title='Évolution des NO2, PM10 et PM2.5 en 2013 en Île-de-France',
    mapbox_style="white-bg",
    mapbox_zoom=7.5,
    mapbox_center = {'lon': 2.49, 'lat': 48.69},
)

fig.update_layout(autosize=False,
                height=600,
                width=800,
                margin={"r":0,"t":80,"l":0,"b":0},
)

plot(fig)


# In[19]:


fig = go.Figure()

fig.add_trace(go.Choroplethmapbox(
    geojson=geo_json,
    locations=df['departement'],
    featureidkey="properties.code",
    z=df['polluants_2014'],
    zmin= 0,
    zmax= 70,
    colorscale="YlGnBu",
    marker_opacity=0.7,
    marker_line_width=0.1,
    colorbar_title='Niveau des polluants en μm',
     
))


fig.update_layout(
    title='Évolution des NO2, PM10 et PM2.5 en 2014 en Île-de-France',
    mapbox_style="white-bg",
    mapbox_zoom=7.5,
    mapbox_center = {'lon': 2.49, 'lat': 48.69},
)

fig.update_layout(autosize=False,
                height=600,
                width=800,
                margin={"r":0,"t":80,"l":0,"b":0},
)

plot(fig)


# In[20]:


fig = go.Figure()

fig.add_trace(go.Choroplethmapbox(
    geojson=geo_json,
    locations=df['departement'],
    featureidkey="properties.code",
    z=df['polluants_2015'],
    zmin= 0,
    zmax= 70,
    colorscale="YlGnBu",
    marker_opacity=0.7,
    marker_line_width=0.1,
    colorbar_title='Niveau des polluants en μm',
     
))


fig.update_layout(
    title='Évolution des NO2, PM10 et PM2.5 en 2015 en Île-de-France',
    mapbox_style="white-bg",
    mapbox_zoom=7.5,
    mapbox_center = {'lon': 2.49, 'lat': 48.69},
)

fig.update_layout(autosize=False,
                height=600,
                width=800,
                margin={"r":0,"t":80,"l":0,"b":0},
)

plot(fig)


# In[21]:


fig = go.Figure()

fig.add_trace(go.Choroplethmapbox(
    geojson=geo_json,
    locations=df['departement'],
    featureidkey="properties.code",
    z=df['polluants_2016'],
    zmin= 0,
    zmax= 70,
    colorscale="YlGnBu",
    marker_opacity=0.7,
    marker_line_width=0.1,
    colorbar_title='Niveau des polluants en μm',
     
))


fig.update_layout(
    title='Évolution des NO2, PM10 et PM2.5 en 2016 en Île-de-France',
    mapbox_style="white-bg",
    mapbox_zoom=7.5,
    mapbox_center = {'lon': 2.49, 'lat': 48.69},
)

fig.update_layout(autosize=False,
                height=600,
                width=800,
                margin={"r":0,"t":80,"l":0,"b":0},
)

plot(fig)


# In[11]:


fig = go.Figure()

fig.add_trace(go.Choroplethmapbox(
    geojson=geo_json,
    locations=df['departement'],
    featureidkey="properties.code",
    z=df['polluants_2017'],
    zmin= 0,
    zmax= 70,
    colorscale="YlGnBu",
    marker_opacity=0.7,
    marker_line_width=0.1,
    colorbar_title='Niveau des polluants en μm',
     
))


fig.update_layout(
    title='Évolution des NO2, PM10 et PM2.5 en 2017 en Île-de-France',
    mapbox_style="white-bg",
    mapbox_zoom=7.5,
    mapbox_center = {'lon': 2.49, 'lat': 48.69},
)

fig.update_layout(autosize=False,
                height=600,
                width=800,
                margin={"r":0,"t":80,"l":0,"b":0},
)

plot(fig)


# In[ ]:





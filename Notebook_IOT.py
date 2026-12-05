#!/usr/bin/env python
# coding: utf-8

# ## Notebook_IOT
# 
# null

# In[2]:


import random
import time
from datetime import datetime

while True:
    sensor_data = {
        "SensorId": f"SENSOR_{random.randint(1,5):03d}",
        "Temperature": round(random.uniform(20,45),2),
        "Humidity": round(random.uniform(30,90),2),
        "Timestamp": datetime.now().isoformat()
    }

    print(sensor_data)

    time.sleep(2)


# In[3]:


get_ipython().system('pip install azure-eventhub')


# In[4]:


import json
import time
import random
from datetime import datetime, timezone
from azure.eventhub import EventHubProducerClient, EventData

# Add your Eventstream connection details
CONNECTION_STR = "Enter connection string"
EVENTHUB_NAME = "Enter your eventhub name"

producer = EventHubProducerClient.from_connection_string(
    conn_str=CONNECTION_STR,
    eventhub_name=EVENTHUB_NAME
)

try:
    while True:
        sensor_data = {
            "SensorId": f"SENSOR_{random.randint(1,5):03d}",
            "Temperature": round(random.uniform(20,45), 2),
            "Humidity": round(random.uniform(30,90), 2),
            "Timestamp": datetime.now(timezone.utc).isoformat()
        }

        batch = producer.create_batch()
        batch.add(EventData(json.dumps(sensor_data)))
        producer.send_batch(batch)

        print("Sent:", sensor_data)
        time.sleep(2)

except KeyboardInterrupt:
    print("Stopped sending data")

finally:
    producer.close()


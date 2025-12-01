from crewai import Crew,Process
from tasks import research_task,write_task
from agents import news_researcher,news_writer
import neatlogs
neatlogs.init("894cb7f202176714bba62239f81bc52939e8c5c")

## Forming the tech focused crew with some enhanced configuration
crew=Crew(
    agents=[news_researcher,news_writer],
    tasks=[research_task,write_task],
    process=Process.sequential,

)

## starting the task execution process wiht enhanced feedback

result=crew.kickoff(inputs={'topic':'AI in healthcare'})
print(result)

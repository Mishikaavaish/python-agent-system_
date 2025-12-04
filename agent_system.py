# Memory class - stores stuff
class Memory:
    def __init__(self):
        self.data = []
    
    def store(self, thing):
        self.data.append(thing)
    
    def retrieve(self):
        return self.data
    
    def clear(self):
        self.data = []


# base tool class
class Tool:
    def __init__(self, name):
        self.name = name
    
    def execute(self, input):
        pass


# search tool - searches stuff
class SearchTool(Tool):
    def __init__(self):
        super().__init__("SearchTool")
    
    def execute(self, query):
        result = "Found some results for: " + query
        return result


# summary tool - makes summaries
class SummaryTool(Tool):
    def __init__(self):
        super().__init__("SummaryTool")
    
    def execute(self, text):
        # just take first 30 chars
        if len(text) > 30:
            return text[:30] + "..."
        else:
            return text


# main agent class
class Agent:
    def __init__(self, name, role, memory, tools):
        self.name = name
        self.role = role
        self.memory = memory
        self.tools = tools
    
    def think(self, task):
        thought = self.name + " is thinking about: " + task
        print(thought)
        self.memory.store(thought)
    
    def act(self, tool_name, input):
        # find the tool
        result = None
        for t in self.tools:
            if t.name == tool_name:
                result = t.execute(input)
                break
        
        if result:
            self.memory.store("Used " + tool_name + " with result: " + result)
            return result
        else:
            return "tool not found"
    
    def run(self, task):
        print("Starting agent:", self.name)
        print("Role:", self.role)
        print("")
        
        # first think about it
        self.think(task)
        
        # then do search
        search_result = self.act("SearchTool", task)
        print("Search result:", search_result)
        
        # then summarize
        summary = self.act("SummaryTool", search_result)
        print("Summary:", summary)
        
        print("")
        print("Done!")


# testing the code
my_memory = Memory()

search = SearchTool()
summary = SummaryTool()

my_agent = Agent("Bob", "student helper", my_memory, [search, summary])

my_agent.run("python basics")

print("")
print("What's in memory:")
for item in my_memory.retrieve():
    print("-", item)
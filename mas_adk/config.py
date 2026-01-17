from typing import List, Optional, Dict
from pydantic import BaseModel

class MessageConfig(BaseModel):
    role: str
    content: str

class AgentConfig(BaseModel):
    name: str
    model: Optional[str] = "doubao-pro"
    prompt: Optional[List[MessageConfig]] = []

class MemoryConfig(BaseModel):
    short_term_ttl: Optional[int] = 10
    long_term_enabled: Optional[bool] = False
    compression_threshold: Optional[int] = 1000

class KnowledgeConfig(BaseModel):
    collection_name: str
    embedding_model: Optional[str] = "doubao-embedding"

class TracingConfig(BaseModel):
    enabled: bool = True
    exporter: str = "console"

class A2AConfig(BaseModel):
    enabled: bool = False
    hub_name: Optional[str] = "default"

class ShowcaseConfig(BaseModel):
    enable_google: bool = False
    enable_volc: bool = False
    # Optional overrides for specific agents 
    google_agent_name: str = "GoogleTravelConcierge"
    volc_agent_name: str = "VolcTravelPlanner"

class AppConfig(BaseModel):
    agent: AgentConfig
    memory: Optional[MemoryConfig] = MemoryConfig()
    knowledge: Optional[KnowledgeConfig] = None
    a2a: Optional[A2AConfig] = None
    tracing: Optional[TracingConfig] = TracingConfig()
    showcase: Optional[ShowcaseConfig] = ShowcaseConfig()

def load_config(path: str) -> AppConfig:
    import yaml
    with open(path, "r") as f:
        data = yaml.safe_load(f)
    return AppConfig(**data)

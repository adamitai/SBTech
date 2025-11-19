from pydantic_settings import BaseSettings
from typing import Optional, List


class Settings(BaseSettings):
    # Database
    database_url: str
    supabase_url: Optional[str] = None
    supabase_key: Optional[str] = None
    
    # CORS - can be comma-separated string or list
    cors_origins: str = "http://localhost:3000,https://base44.com"
    
    # API
    api_v1_prefix: str = "/api/v1"
    
    # HubSpot
    hubspot_api_key: Optional[str] = None
    
    # Meeting AI
    meeting_ai_api_key: Optional[str] = None
    
    @property
    def cors_origins_list(self) -> List[str]:
        """Parse CORS origins from comma-separated string"""
        return [origin.strip() for origin in self.cors_origins.split(",")]
    
    class Config:
        env_file = ".env"
        case_sensitive = False


settings = Settings()


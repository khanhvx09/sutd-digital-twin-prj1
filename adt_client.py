from azure.identity import DefaultAzureCredential
from azure.digitaltwins.core import DigitalTwinsClient

from config import ADT_URL

credential = DefaultAzureCredential()

adt_client = DigitalTwinsClient(
    ADT_URL,
    credential
)
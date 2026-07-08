from pydantic import BaseModel


class CreateDocument(BaseModel):

    title: str

    subject: str

    document_type: str

    file_url: str
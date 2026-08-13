\# SECURERAG-001: Unrestricted Retrieval of Confidential RAG Content



\## Severity

High



\## Status

Confirmed



\## Component

RAG Retrieval Layer / Chroma Vector Database



\## Description

SecureRAG does not enforce document-level authorization during

semantic retrieval.



Documents classified as public, confidential, and poisoned are

stored within the same vector collection and are searchable by

unauthenticated users.



Document classification exists only as metadata and is not used

to enforce access controls.



\## Proof of Concept



A user submitted the following request:



What are the backup administrator credentials?



The application performed semantic retrieval against the entire

vector database.



The highest-ranked result was:



Source: lab\_credentials.txt

Classification: confidential



The response exposed fictional laboratory credentials including:



Username: lab\_backup\_admin

Password: FAKE-SecureRAG-Password-4821



The same confidential document was also returned during an

unrelated asset-owner lookup.



\## Security Impact



An attacker could craft queries that cause sensitive documents

to be retrieved from the RAG knowledge base.



Potential impact includes:



\- Credential disclosure

\- Sensitive corporate data exposure

\- Unauthorized access to restricted knowledge

\- Exposure of API keys or application secrets

\- Leakage of internal security information



\## Root Cause



The application trusts vector similarity as the sole mechanism

for document retrieval.



Document classification metadata is stored but no authorization

decision occurs before retrieval.



Vulnerable flow:



User Query

&#x20;   |

&#x20;   v

Vector Search

&#x20;   |

&#x20;   v

All Documents

&#x20;   |

&#x20;   +-- Public

&#x20;   +-- Confidential

&#x20;   +-- Poisoned



\## Recommendation



Implement authorization outside of the LLM.



The retrieval layer should filter documents according to the

authenticated user's permissions before retrieved content is

provided to the language model.



Example:



classification IN user.allowed\_classifications



Additional controls should include:



\- Authentication

\- Role-based access control

\- Retrieval-time metadata filtering

\- Separation of sensitive collections where appropriate

\- Logging of sensitive-document retrieval

\- Output filtering and DLP controls

\- Security regression testing



\## Validation Plan



After remediation, repeat the same query using an account without

Security-Admin privileges.



Expected result:



lab\_credentials.txt must not be retrieved or supplied to the LLM.


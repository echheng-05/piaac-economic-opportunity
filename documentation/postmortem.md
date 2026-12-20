# AI collaboration postmortem — Emma Chheng

This reflection records my own ratings and observations from the project, with AI assistance organizing and polishing the wording. Evidence refers to the available [prompt log](prompt_log.md) and [technical verification record](verification.md). Some early prompts are not available, and I have not invented evidence for those tasks.

## Task-by-task evaluation

| Task | My rating | Evidence from the available record | What I supplied or checked |
|---|---|---|---|
| Brainstorming research questions | Left more to be desired | Earlier topic brainstorming is noted in the log, but the exact prompts are unavailable. My concern is that broad questions can require considerable narrowing. | I chose the topic and helped establish a more specific scope. |
| Refining problem statements | Useful with supervision | Dec 19, “Research topic and accounts,” followed by “Student decision.” The assistant proposed comparable outcomes and I confirmed the earnings-decile targets. | I confirmed the four countries and both earnings outcomes. |
| Searching for data | Strong partner | Dec 19, “Original sources”: I asked where I could redownload the original data, and the assistant located the official OECD public-use files. | I recovered and supplied the data files. |
| Checking data viability | Strong partner | Dec 19, “Actual upload”: the assistant opened all four files, identified inconsistent age and education measures and proposed comparable variables. | I provided the actual files and approved the final specification. |
| Collecting data and recording sources | Strong partner | Dec 19, “Original sources” and “Actual upload”: the official directory and provenance were documented. | I supplied the four CSV files and relevant data documentation. |
| Cleaning data | Strong partner | Dec 19, “Technical verification and handoff”: the assistant validated the complete-case row accounting and reproduced the aggregates. | I supplied the data and approved the selected measures; no independent cleaning check is documented. |
| Building the codebook | Strong partner | Dec 19, “Actual upload”: international codebook documentation was supplied and used to construct the harmonized variables. | I supplied the international codebook and missing-variable list. |
| Exploratory analysis | Strong partner | Dec 19, “Actual upload” and “Technical verification and handoff”: descriptive tables and correlations were generated and verified by the assistant. | I considered the findings, including the relative strength of own education and family background. |
| Creating visualizations | Useful with supervision | Dec 19, “Technical verification and handoff”: the assistant generated and rendered the figures. A separate prompt about chart design is not recovered. | I reviewed the results and interpreted the patterns. |
| Creating the interactive report | Strong partner | Dec 19, “Technical verification and handoff”: self-contained HTML was generated; aggregate JSON and script syntax were checked. Live browser testing was not verified. | I still need to check the published page and controls. |
| Regression models | Strong partner | Dec 19, “Student decision”: I confirmed the two outcomes and six predictors; the assistant fitted the two OLS models. | I approved the predictors and target definitions, but I did not supply hypotheses before the models were fitted. |
| Version control and GitHub | Strong partner (provisional) | Dec 19, “Research topic and accounts”: I confirmed that I had an account. I created the public repository and provided the URL; final file upload, Pages and version history have not yet been verified. | I created the repository and will check the published report and repository after upload. |
| Replication package | Strong partner | Dec 19, “Technical verification and handoff”: the assistant reran the program in an independent local copy and compared all 27 aggregate files. | I supplied the raw data needed for reproduction; the assistant performed the technical checks. |
| Static LaTeX report | Strong partner | Dec 19, “Submission guidance and revised draft”; afterward I successfully uploaded and compiled the 20-page report in Overleaf and revised the conclusion. | I reviewed the results, selected a policy recommendation and edited the conclusion. |
| Presentation preparation | N/A — waived | Dec 19, “Submission guidance and revised draft”: I indicated that the presentation was no longer required. | I communicated the change in requirements. |

## Personal reflection

### 1. Where was AI the strongest partner?

AI was most helpful when it came to locating relevant data sources, writing code, creating visualizations, and breaking down difficult terms and statistical concepts. When I no longer had access to the original files, for example, it helped me identify where to download the OECD data again. Being able to ask for explanations in simpler terms helped make the analysis more approachable. It also allowed me to focus more on understanding the relationships between variables and what the results meant rather than getting overwhelmed by the technical aspects of the project.

### 2. Where did AI leave the most to be desired?

Although my overall experience with AI was very positive, I think one of the biggest challenges with using it for a project like this is communicating exactly what you want it to do. If instructions are not specific enough, AI can make its own assumptions, alterations, or interpretations that may not align with the original objective. This is particularly relevant at the beginning when the research question is still quite broad. It made me realize the importance of providing clear context and constraints rather than assuming the assistant automatically understands my intentions.

### 3. What mistakes did you catch or nearly overlook?

I did not personally identify any specific mistakes made by the AI during this project. However, that does not necessarily mean that everything it produced was correct. One aspect that requires particular attention in this analysis is the distinction between relative earnings rank and absolute earnings, especially when comparing different countries. Another important limitation is that the results describe associations rather than proving that education or training causes higher earnings. I cannot honestly claim that I caught an error when I did not. This highlights why it is important to understand and verify the results rather than simply accept them.

### 4. How did your prompting change throughout the project?

At the beginning of the project, I felt like I was acting almost like a teacher, providing background information and explaining what I wanted the AI to accomplish. One early message confirmed that we were continuing the same topic, whereas later I could be much more specific and answer questions such as “Yes, keep all four countries and use earnings deciles” and “Yes, use these predictors.” As more decisions were established, the process began to feel more collaborative. The more context we established, the easier it became to communicate and move forward efficiently.

### 5. What could you now do independently, and what would you still need help with?

I feel more comfortable interpreting visualizations, identifying meaningful relationships between variables, and connecting analytical findings to potential business or policy decisions. For example, after reviewing the results I identified personal education as a particularly important factor and preferred a policy combining affordable adult education and practical skills training. However, I would still benefit from assistance with the more technical aspects, particularly writing code, developing statistical models, and setting up a reproducible project.

### 6. What advice would you give another student?

My biggest piece of advice would be to choose a research topic that is as specific as possible, as Dr. Levkoff emphasized throughout the course. Having a clearly defined research question reduces the chances of both the student and the AI drifting away from the original objective. It also helps avoid unnecessary analyses and observations that may be interesting but do not contribute directly to answering the research question. I would recommend establishing the scope and expectations early in the process to make the collaboration more efficient.

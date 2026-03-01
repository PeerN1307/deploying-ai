import gradio as gr
import sys
import os

sys.path.append(os.path.dirname(os.path.dirname(__file__)))

from assignment_chat.services.translation_service import translate_hi_to_en
from assignment_chat.services.record_parser import parse_record_to_dict
from assignment_chat.services.compliance_service import assess_ontario_compliance
from assignment_chat.services.rag_service import semantic_search
from assignment_chat.services.guardrails import check_guardrails


BOT_PERSONALITY = (
    "I’m ImmuniCheck — a calm and structured Ontario school immunization assistant. "
    "I focus strictly on vaccine compliance and Ontario schedule guidance."
)

MAX_MEMORY = 8


def trim_memory(history):
    return history[-MAX_MEMORY:]


def respond(message, history):

    blocked = check_guardrails(message)
    if blocked:
        history.append((message, blocked))
        return "", trim_memory(history)

    if any(word in message.lower() for word in ["require", "schedule", "ontario", "dose"]):
        answer = semantic_search(message)
        history.append((message, answer))
        return "", trim_memory(history)

    translated = translate_hi_to_en(message)
    record = parse_record_to_dict(translated)

    if not record:
        reply = (
            f"{BOT_PERSONALITY}\n\n"
            "I translated your message but could not extract vaccine dose counts.\n"
            "Please provide something like:\n"
            "DPT 3, OPV 4, MMR 1, BCG 1"
        )
        history.append((message, reply))
        return "", trim_memory(history)

    compliance = assess_ontario_compliance(record)

    reply = (
        f"{BOT_PERSONALITY}\n\n"
        f"Translated record:\n{translated}\n\n"
        f"Parsed record:\n{record}\n\n"
        f"Compliance Status: {compliance['status']}\n\n"
        f"Missing doses:\n" +
        ("\n".join(compliance["missing"]) if compliance["missing"] else "None") +
        "\n\nExtra doses:\n" +
        ("\n".join(compliance["extra_doses"]) if compliance["extra_doses"] else "None")
    )

    history.append((message, reply))
    return "", trim_memory(history)


with gr.Blocks() as demo:
    gr.Markdown("# ImmuniCheck — Ontario School Compliance Assistant")
    chatbot = gr.Chatbot()
    msg = gr.Textbox(label="Enter immunization record (Hindi or English) or ask a schedule question")
    clear = gr.Button("Clear Chat")

    state = gr.State([])

    msg.submit(respond, [msg, state], [msg, chatbot])
    clear.click(lambda: ([], []), None, [state, chatbot])

demo.launch()
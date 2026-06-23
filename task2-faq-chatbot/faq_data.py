"""
FAQ knowledge base for the chatbot.
Each entry is a dict with a canonical question and its answer.
In a real deployment, this would be loaded from a database, CSV, or CMS.
"""

FAQS = [
    {
        "question": "What are your shipping times?",
        "variants": [
            "What are your shipping times?",
            "How long does delivery take?",
            "When will my package arrive?",
            "How many days for shipping?",
        ],
        "answer": "Standard shipping takes 3 to 5 business days within the country. "
                   "Express shipping arrives in 1 to 2 business days."
    },
    {
        "question": "How do I track my order?",
        "variants": [
            "How do I track my order?",
            "Where is my package right now?",
            "How can I see my order status?",
            "Track my shipment",
        ],
        "answer": "Once your order ships, you'll receive a tracking link by email. "
                   "You can also find it under Account > Orders on our website."
    },
    {
        "question": "What is your return policy?",
        "variants": [
            "What is your return policy?",
            "Can I get my money back?",
            "How do I return an item?",
            "I want a refund for my order",
        ],
        "answer": "You can return any unused item within 30 days of delivery for a full refund. "
                   "Items must be in their original packaging."
    },
    {
        "question": "How do I cancel my order?",
        "variants": [
            "How do I cancel my order?",
            "I want to cancel my purchase",
            "Can I stop my order before it ships?",
        ],
        "answer": "You can cancel an order within 1 hour of placing it from the Orders page. "
                   "After that, please contact support to cancel before it ships."
    },
    {
        "question": "Do you ship internationally?",
        "variants": [
            "Do you ship internationally?",
            "Can you deliver to other countries?",
            "Do you deliver outside the country?",
        ],
        "answer": "Yes, we ship to over 40 countries. International delivery typically "
                   "takes 7 to 14 business days depending on the destination."
    },
    {
        "question": "What payment methods do you accept?",
        "variants": [
            "What payment methods do you accept?",
            "Can I pay with my card?",
            "Do you accept PayPal?",
            "What ways can I pay?",
        ],
        "answer": "We accept all major credit and debit cards, PayPal, and UPI for domestic orders."
    },
    {
        "question": "How can I contact customer support?",
        "variants": [
            "How can I contact customer support?",
            "How do I talk to a human?",
            "Is there a support email or chat?",
        ],
        "answer": "You can reach us via live chat on this page, or email support@example.com. "
                   "Our team replies within 24 hours."
    },
    {
        "question": "Is my payment information secure?",
        "variants": [
            "Is my payment information secure?",
            "Is it safe to pay with my card here?",
            "Will my card details be stored?",
        ],
        "answer": "Yes, all payments are processed through encrypted, PCI-compliant gateways. "
                   "We never store your full card details."
    },
    {
        "question": "Can I change my shipping address after ordering?",
        "variants": [
            "Can I change my shipping address after ordering?",
            "I entered the wrong address, can I fix it?",
            "How do I update my delivery address?",
        ],
        "answer": "If your order hasn't shipped yet, you can update the address from your "
                   "Orders page or by contacting support immediately."
    },
    {
        "question": "Do you offer discounts for bulk orders?",
        "variants": [
            "Do you offer discounts for bulk orders?",
            "Is there a discount for buying in bulk?",
            "Do you have wholesale pricing?",
        ],
        "answer": "Yes, orders above 20 units qualify for bulk pricing. "
                   "Contact our sales team for a custom quote."
    },
]

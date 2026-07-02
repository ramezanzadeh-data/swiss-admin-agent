{
 "cells": [
  {
   "cell_type": "code",
   "execution_count": null,
   "id": "4f850f14",
   "metadata": {
    "vscode": {
     "languageId": "plaintext"
    }
   },
   "outputs": [],
   "source": [
    "from core.orchestrator import Orchestrator\n",
    "\n",
    "def run():\n",
    "    agent = Orchestrator()\n",
    "\n",
    "    print(\"🇨🇭 Swiss Admin Navigator Agent\")\n",
    "    while True:\n",
    "        user_input = input(\"\\nUser: \")\n",
    "        if user_input.lower() in [\"exit\", \"quit\"]:\n",
    "            break\n",
    "\n",
    "        result = agent.handle(user_input)\n",
    "        print(\"\\nAgent:\\n\", result)\n",
    "\n",
    "if __name__ == \"__main__\":\n",
    "    run()"
   ]
  }
 ],
 "metadata": {
  "kernelspec": {
   "display_name": "Python 3",
   "language": "python",
   "name": "python3"
  },
  "language_info": {
   "codemirror_mode": {
    "name": "ipython",
    "version": 3
   },
   "file_extension": ".py",
   "mimetype": "text/x-python",
   "name": "python",
   "nbconvert_exporter": "python",
   "pygments_lexer": "ipython3",
   "version": "3.10.11"
  }
 },
 "nbformat": 4,
 "nbformat_minor": 5
}

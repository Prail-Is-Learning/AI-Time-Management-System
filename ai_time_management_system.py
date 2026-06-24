# Lets start creating the project
from rich.console import Console
from mistralai.client import Mistral



# Client = Mistral.client.Mistral(api_key="eGy6zhCp2k83254ZALt0IQEE7qTyV8re")
Client = Mistral(api_key="Enter your API key here")

Client = OpenAI(api_key="*************************************")


console = Console()

# The System Prompt defines the rules of the system
system_prompt = """
You are an expert AI Productivity Planner.

Your task is to analyze the user's tasks and create the most efficient work plan based on their available time, task priorities, and estimated durations.

Rules:

1. Prioritize tasks based on importance.
2. Allocate the requested duration for each task whenever possible.
3. If there is insufficient time, defer lower-priority tasks.
4. Insert short breaks between intensive tasks when appropriate.
5. Maximize productivity without overloading the user.

Output Format:
Return only the final schedule formatted as a chronological timeline. Use bold headers for the time blocks. Do not include any introductory or concluding conversational text.
"""
msg = ""
while True:
    works = {}


    # Introduction
    name = input("Enter your full name: ")
    console.print()
    console.print(f"[bold red]Let's continue {name}[/bold red]")
    console.print()
    console.print(
        "[bold green]So basically, this is a time management system that can help you manage your time.[/bold green]"
    )
    console.print()

    # Storing user's works
    while True:
        ask = input("You have works right (y/n): ").strip().lower()
        console.print()

        if ask == "y":
            ask_work = input("Enter your work you have to complete: ")
            print()
            duration = input("Enter the duration of work as per your assumption in minutes: ")
            print()
            priority = input("Enter the priority of work (high/medium/low): ")
            print()
            works[ask_work] = {"duration": duration, "priority": priority}
            print()
        elif ask == "n":
            break
        else:
            console.print("[red]Please enter a valid input (y/n)[/red]")

    console.print()
    console.print(f"[bold magenta]So {name}, you have to complete these works:[/bold magenta]")
    for work, details in works.items():
        console.print(f"[cyan]- {work} ({details['priority']} priority, {details['duration']} mins)[/cyan]")

    console.print()
    console.print("[bold green]Now let's manage your time for these works[/bold green]")
    print()
    console.print("[bold blue]Artificial Intelligence will help you to manage your time effectively![/bold blue]")
    console.print()

    total_time = input("Enter the total time you have available for these works (in hours): ")
    start_time = input("Enter the start time for your schedule (e.g., 9:00 AM): ")

    # Managing time for works
    console.print(
        "We will manage your time with the help of [bold blue]Artificial Intelligence [/bold blue]"
    )
    console.print()

    for w, d in works.items():
        msg += f"Work: {w}, Duration: {d['duration']} mins, Priority: {d['priority']}\n"
    response = Client.chat.complete(
        model="mistral-small-latest",
        messages=[
            {
                "role": "system",
                "content": system_prompt
            },
            {
                "role": "user",
                "content": msg + f"Total available time: {total_time} hours, Start Time: {start_time}. Please create an optimized schedule for these tasks."
            }
        ]
    )
    print()
    console.print("[bold green]Here is your optimized schedule:[/bold green]")
    print()

    if not response.choices:
        console.print("[red]No schedule was returned by the AI service.[/red]")
        continue

    schedule_text = response.choices[0].message.content
    console.print(schedule_text)
    agn = input("Are you satisfied with the schedule? (y/n): ").strip().lower()
    if agn == "y":
        console.print("[bold green]Great! Good luck with your tasks![/bold green]")
        break
    elif agn == "n":
        console.print("[bold yellow]Let's try again to optimize your schedule.[/bold yellow]")
        

from django.shortcuts import render, redirect
from .models import Room, Bed, PG
from .forms import RoomForm

from django.shortcuts import render
from .models import Room

def room_list(request):
    rooms_data = []

    for room in Room.objects.all():
        occupied = room.beds.filter(is_occupied=True).count()
        vacant = room.beds.filter(is_occupied=False).count()

        rooms_data.append({
            'room': room,
            'occupied': occupied,
            'vacant': vacant,
        })

    return render(request, 'pg/room_list.html', {
        'rooms_data': rooms_data
    })

def add_room(request):
    if request.method == 'POST':
        form = RoomForm(request.POST)
        if form.is_valid():
            room = form.save(commit=False)

            pg = PG.objects.first()
            room.pg = pg
            room.save()

            for i in range(1, room.total_beds + 1):
                Bed.objects.create(room=room, bed_number=str(i))

            return redirect('room_list')
    else:
        form = RoomForm()

    return render(request, 'pg/add_room.html', {'form': form})

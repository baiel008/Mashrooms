from fastapi import FastAPI
import joblib
import uvicorn
from pydantic import BaseModel


mushroom_app = FastAPI()

scaler = joblib.load('scaler.pkl')
model = joblib.load('tree_model.pkl')


class MushroomSchema(BaseModel):
    cap_shape: str
    cap_surface: str
    cap_color: str
    bruises: str
    odor: str
    gill_attachment: str
    gill_spacing: str
    gill_size: str
    gill_color: str
    stalk_shape: str
    stalk_root: str
    stalk_surface_above_ring: str
    stalk_surface_below_ring: str
    stalk_color_above_ring: str
    stalk_color_below_ring: str
    veil_color: str
    ring_number: str
    ring_type: str
    spore_print_color: str
    population: str
    habitat: str


@mushroom_app.post('/predict/')
async def predict(mushroom: MushroomSchema):
    mushroom_dict = mushroom.dict()

    new_cap_shape = mushroom_dict.pop('cap_shape')
    mushroom_cap_shape =[1 if new_cap_shape == 'c' else 0,
                         1 if new_cap_shape == 'f' else 0,
                         1 if new_cap_shape == 'k' else 0,
                         1 if new_cap_shape == 's' else 0,
                         1 if new_cap_shape == 'x' else 0,

                         ]


    new_cap_surface = mushroom_dict.pop('cap_surface')
    mushroom_cap_surface = [
        1 if new_cap_surface == 'g' else 0,
        1 if new_cap_surface == 's' else 0,
        1 if new_cap_surface == 'y' else 0,

    ]

    new_cap_color = mushroom_dict.pop('cap_color')
    mushroom_cap_color = [
        1 if new_cap_color == 'c' else 0,
        1 if new_cap_color == 'e' else 0,
        1 if new_cap_color == 'g' else 0,
        1 if new_cap_color == 'n' else 0,
        1 if new_cap_color == 'p' else 0,
        1 if new_cap_color == 'r' else 0,
        1 if new_cap_color == 'u' else 0,
        1 if new_cap_color == 'w' else 0,
        1 if new_cap_color == 'y' else 0,
    ]


    new_bruises = mushroom_dict.pop('bruises')
    mushroom_bruises = [
        1 if new_bruises== 't' else 0,
    ]


    new_odor = mushroom_dict.pop('odor')
    mushroom_odor = [
        1 if new_odor == 'c' else 0,
        1 if new_odor == 'f' else 0,
        1 if new_odor == 'l' else 0,
        1 if new_odor == 'm' else 0,
        1 if new_odor == 'n' else 0,
        1 if new_odor == 'p' else 0,
        1 if new_odor == 's' else 0,
        1 if new_odor == 'y' else 0,
    ]


    new_gill_attachment = mushroom_dict.pop('gill_attachment')
    mushroom_gill_attachment = [
        1 if new_gill_attachment == 'f' else 0,
    ]



    new_gill_spacing = mushroom_dict.pop('gill_spacing')
    mushroom_gill_spacing = [
        1 if new_gill_spacing == 'w' else 0,
    ]


    new_gill_size = mushroom_dict.pop('gill_size')
    mushroom_gill_size = [
        1 if new_gill_size == 'n' else 0,
    ]


    new_gill_color = mushroom_dict.pop('gill_color')
    mushroom_gill_color = [
        1 if new_gill_color == 'e' else 0,
        1 if new_gill_color == 'g' else 0,
        1 if new_gill_color == 'h' else 0,
        1 if new_gill_color == 'k' else 0,
        1 if new_gill_color == 'n' else 0,
        1 if new_gill_color == 'o' else 0,
        1 if new_gill_color == 'p' else 0,
        1 if new_gill_color == 'r' else 0,
        1 if new_gill_color == 'u' else 0,
        1 if new_gill_color == 'w' else 0,
        1 if new_gill_color == 'y' else 0,
    ]


    new_stalk_shape = mushroom_dict.pop('stalk_shape')
    mushroom_stalk_shape = [
        1 if new_stalk_shape == 't' else 0,
    ]


    new_stalk_root = mushroom_dict.pop('stalk_root')
    mushroom_stalk_root = [
        1 if new_stalk_root == 'c' else 0,
        1 if new_stalk_root == 'e' else 0,
        1 if new_stalk_root == 'r' else 0,
    ]



    new_stalk_surface_above_ring = mushroom_dict.pop('stalk_surface_above_ring')
    mushroom_stalk_surface_above_ring = [
        1 if new_stalk_surface_above_ring == 'k' else 0,
        1 if new_stalk_surface_above_ring == 's' else 0,
        1 if new_stalk_surface_above_ring == 'y' else 0,
    ]


    new_stalk_surface_below_ring = mushroom_dict.pop('stalk_surface_below_ring')
    mushroom_stalk_surface_below_ring = [
        1 if new_stalk_surface_below_ring == 'k' else 0,
        1 if new_stalk_surface_below_ring == 's' else 0,
        1 if new_stalk_surface_below_ring == 'y' else 0,
    ]


    new_stalk_color_above_ring = mushroom_dict.pop('stalk_color_above_ring')
    mushroom_stalk_color_above_ring = [
        1 if new_stalk_color_above_ring == 'c' else 0,
        1 if new_stalk_color_above_ring == 'e' else 0,
        1 if new_stalk_color_above_ring == 'g' else 0,
        1 if new_stalk_color_above_ring == 'n' else 0,
        1 if new_stalk_color_above_ring == 'o' else 0,
        1 if new_stalk_color_above_ring == 'p' else 0,
        1 if new_stalk_color_above_ring == 'w' else 0,
        1 if new_stalk_color_above_ring == 'y' else 0,
    ]


    new_stalk_color_below_ring = mushroom_dict.pop('stalk_color_below_ring')
    mushroom_stalk_color_below_ring = [
        1 if new_stalk_color_below_ring == 'c' else 0,
        1 if new_stalk_color_below_ring == 'e' else 0,
        1 if new_stalk_color_below_ring == 'g' else 0,
        1 if new_stalk_color_below_ring == 'n' else 0,
        1 if new_stalk_color_below_ring == 'o' else 0,
        1 if new_stalk_color_below_ring == 'p' else 0,
        1 if new_stalk_color_below_ring == 'w' else 0,
        1 if new_stalk_color_below_ring == 'y' else 0,
    ]


    new_veil_color= mushroom_dict.pop('veil_color')
    mushroom_veil_color = [
        1 if new_veil_color == 'o' else 0,
        1 if new_veil_color == 'w' else 0,
        1 if new_veil_color == 'y' else 0,
    ]


    new_ring_number = mushroom_dict.pop('ring_number')
    mushroom_ring_number = [
        1 if new_ring_number == 'o' else 0,
        1 if new_ring_number == 't' else 0,
    ]

    new_ring_type = mushroom_dict.pop('ring_type')
    mushroom_ring_type = [
        1 if new_ring_type == 'f' else 0,
        1 if new_ring_type == 'l' else 0,
        1 if new_ring_type == 'n' else 0,
        1 if new_ring_type == 'p' else 0,
    ]

    new_spore_print_color = mushroom_dict.pop('spore_print_color')
    mushroom_spore_print_color = [
        1 if new_spore_print_color == 'h' else 0,
        1 if new_spore_print_color == 'k' else 0,
        1 if new_spore_print_color == 'n' else 0,
        1 if new_spore_print_color == 'o' else 0,
        1 if new_spore_print_color == 'r' else 0,
        1 if new_spore_print_color == 'u' else 0,
        1 if new_spore_print_color == 'w' else 0,
        1 if new_spore_print_color == 'y' else 0,
    ]

    new_population= mushroom_dict.pop('population')
    mushroom_population = [
        1 if new_population == 'c' else 0,
        1 if new_population == 'n' else 0,
        1 if new_population == 's' else 0,
        1 if new_population == 'v' else 0,
        1 if new_population == 'y' else 0,
    ]


    new_habitat = mushroom_dict.pop('habitat')
    mushroom_habitat = [
        1 if new_habitat == 'g' else 0,
        1 if new_habitat == 'l' else 0,
        1 if new_habitat == 'n' else 0,
        1 if new_habitat == 'p' else 0,
        1 if new_habitat == 'u' else 0,
        1 if new_habitat == 'w' else 0,
    ]

    features = list(mushroom_dict.values()) + (
            mushroom_cap_shape + mushroom_cap_surface + mushroom_cap_color + mushroom_bruises + mushroom_odor + mushroom_gill_attachment + mushroom_gill_spacing +
            mushroom_gill_size + mushroom_gill_color + mushroom_stalk_shape + mushroom_stalk_root + mushroom_stalk_surface_above_ring + mushroom_stalk_surface_below_ring +
            mushroom_stalk_color_above_ring + mushroom_stalk_color_below_ring + mushroom_veil_color + mushroom_ring_number + mushroom_ring_type + mushroom_spore_print_color + mushroom_population + mushroom_habitat)


    scaled_data = scaler.transform([features])
    pred = model.predict(scaled_data)[0]

    return {"approved": str(pred)}


if __name__ == '__main__':
    uvicorn.run(mushroom_app, host='127.0.0.1', port=6586)